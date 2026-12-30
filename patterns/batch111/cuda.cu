// One output per mixed-radix state. The API takes ordinary host pointers.
// RTX 4090: nvcc -O3 -std=c++17 -arch=sm_89 -Xcompiler=-fPIC -shared cuda.cu -o libcuts.so
// macOS: clang++ -O3 -std=c++17 -x c++ -dynamiclib cuda.cu -o libcuts.dylib
// Test: clang++ -O2 -std=c++17 -x c++ -DEVALUATE_SELFTEST cuda.cu -o check && ./check
// With nvcc, omit -shared and add -DEVALUATE_SELFTEST to test the GPU.

#include <stddef.h>
#include <stdint.h>
#include <string.h>

#if defined(__CUDACC__) && !defined(EVALUATE_HOST_ONLY)
#include <cuda_runtime.h>
#define CUT_GPU 1
#define CUT_INLINE __host__ __device__ __forceinline__
#else
#define CUT_GPU 0
#define CUT_INLINE inline
#endif

namespace {
struct Table {
    uint32_t rows, cols, stride;
    const uint32_t *axis, *need, *gain;
};

CUT_INLINE uint32_t coordinate(uint32_t s, const uint32_t* triple) {
    return triple[2] + (s / triple[0]) % triple[1];
}

// Width 0 handles arbitrary sizes. Specializations keep the column indices
// in registers, reusing the integer divisions across all rows of a state.
template<unsigned Width>
CUT_INLINE uint32_t first_row(uint32_t s, const Table& a) {
    uint32_t index[Width ? Width : 1];
    if constexpr (Width != 0) {
#if CUT_GPU
#pragma unroll
#endif
        for (unsigned c = 0; c < Width; ++c)
            index[c] = coordinate(s, a.axis + 3 * c);
    }
    for (uint32_t r = 0; r < a.rows; ++r) {
        uint32_t t = a.need[r];
        if (!t) return r + 1;
        const uint32_t* row = a.gain + size_t(r) * a.stride;
        if constexpr (Width != 0) {
#if CUT_GPU
#pragma unroll
#endif
            for (unsigned c = 0; c < Width; ++c) {
                const uint32_t v = row[index[c]];
                t -= v < t ? v : t;
            }
        } else {
            for (uint32_t c = 0; c < a.cols && t; ++c) {
                const uint32_t v = row[coordinate(s, a.axis + size_t(c) * 3)];
                t -= v < t ? v : t;
            }
        }
        if (!t) return r + 1;
    }
    return 0;
}

#if CUT_GPU
template<unsigned Width>
__global__ void evaluate_states(uint32_t n, Table a, uint32_t* out) {
    const uint32_t s = blockIdx.x * blockDim.x + threadIdx.x;
    if (s < n) out[s] = first_row<Width>(s, a);
}
#endif

template<unsigned Width>
int run(uint32_t n, Table a, uint32_t* out) {
#if CUT_GPU
    constexpr unsigned threads = 256;
    const unsigned blocks = 1u + (n - 1u) / threads;
    evaluate_states<Width><<<blocks, threads>>>(n, a, out);
    return int(cudaGetLastError());
#else
    for (uint32_t s = 0; s < n; ++s) out[s] = first_row<Width>(s, a);
    return 0;
#endif
}

int dispatch(uint32_t n, Table a, uint32_t* out) {
    switch (a.cols) {
        case 5: return run<5>(n, a, out);
        case 6: return run<6>(n, a, out);
        case 7: return run<7>(n, a, out);
        case 8: return run<8>(n, a, out);
        case 9: return run<9>(n, a, out);
        case 10: return run<10>(n, a, out);
        case 11: return run<11>(n, a, out);
        case 12: return run<12>(n, a, out);
        case 14: return run<14>(n, a, out);
        default: return run<0>(n, a, out);
    }
}

#if CUT_GPU
int upload(uint32_t** dst, const uint32_t* src, size_t bytes) {
    cudaError_t e = cudaMalloc(reinterpret_cast<void**>(dst), bytes);
    if (e != cudaSuccess) return int(e);
    return int(cudaMemcpy(*dst, src, bytes, cudaMemcpyHostToDevice));
}
#endif
} // namespace

// Return 0 on success, -1 for invalid arguments, -2 for size overflow,
// or the CUDA runtime error code. Read out only on success. Use nonoverlapping
// host buffers holding 3*cols, rows, rows*stride and n uint32_t, respectively.
extern "C" int evaluate(uint32_t n, uint32_t rows, uint32_t cols, uint32_t stride,
                        const uint32_t* axis, const uint32_t* need,
                        const uint32_t* gain, uint32_t* out) {
    if (!n) return 0;
    if (!out || (rows && !need)) return -1;
    constexpr size_t word = sizeof(uint32_t);
    constexpr size_t limit = SIZE_MAX / word;
    if (uint64_t(n) > limit || uint64_t(rows) > limit) return -2;
    const size_t result_bytes = size_t(n) * word;
    if (!rows) {
        memset(out, 0, result_bytes);
        return 0;
    }
    if (!cols) {
        uint32_t answer = 0;
        for (uint32_t r = 0; r < rows; ++r)
            if (!need[r]) { answer = r + 1; break; }
        for (uint32_t s = 0; s < n; ++s) out[s] = answer;
        return 0;
    }
    if (!axis || !gain || !stride) return -1;
    if (uint64_t(cols) * 3 > limit || uint64_t(rows) * stride > limit) return -2;
    for (uint32_t c = 0; c < cols; ++c) {
        const uint32_t* p = axis + size_t(c) * 3;
        if (!p[0] || !p[1] || p[2] >= stride) return -1;
        // Exact maximum for 0 <= s < n, even when a radix is only partly used.
        const uint32_t q = (n - 1u) / p[0];
        const uint32_t largest = q < p[1] ? q : p[1] - 1u;
        if (largest >= stride - p[2]) return -1;
    }
#if CUT_GPU
    uint32_t *da = nullptr, *dn = nullptr, *dg = nullptr, *dest = nullptr;
    int status = upload(&da, axis, size_t(cols) * 3 * word);
    if (!status) status = upload(&dn, need, size_t(rows) * word);
    if (!status) status = upload(&dg, gain, size_t(rows) * stride * word);
    if (!status) status = int(cudaMalloc(reinterpret_cast<void**>(&dest), result_bytes));
    if (!status) status = dispatch(n, {rows, cols, stride, da, dn, dg}, dest);
    // Synchronous copy waits for this kernel and reports execution errors.
    if (!status) status = int(cudaMemcpy(out, dest, result_bytes, cudaMemcpyDeviceToHost));
    uint32_t* buffers[] = {dest, dg, dn, da};
    for (uint32_t* ptr : buffers) {
        if (ptr) {
            const int e = int(cudaFree(ptr));
            if (!status) status = e;
        }
    }
    return status;
#else
    return dispatch(n, {rows, cols, stride, axis, need, gain}, out);
#endif
}

#ifdef EVALUATE_SELFTEST
#include "selftest.hpp"
#endif
