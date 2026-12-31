// Host build and CUDA implementation of rank comparisons.
#include "layout.hpp"
#ifdef __CUDACC__
#include <cuda_runtime.h>
#define QUAL __host__ __device__ __forceinline__
#else
#define QUAL inline
#endif

namespace {
QUAL uint8_t match(const Panel& x, const uint16_t* values, uint32_t i) {
    uint32_t a = x.offset + i % x.left;
    uint32_t b = x.offset + x.left + i / x.left;
    for (uint32_t r = 0; r < x.rows; ++r) {
        if (values[a] < values[b]) return uint8_t(r + 1);
        a += x.left + x.right;
        b += x.left + x.right;
    }
    return 0;
}
#ifdef __CUDACC__
__global__ void apply(const Panel* panels, const uint16_t* values, uint8_t* out) {
    const Panel p = panels[blockIdx.y];
    uint32_t i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < p.left * p.right) out[p.first + i] = match(p, values, i);
}
#endif
} // namespace

extern "C" int rankscreen(uint32_t count, uint32_t size, uint32_t words,
                         const Panel* panels, const uint16_t* values, uint8_t* out) {
    const uint32_t n = check_layout(count, size, words, panels, values, out);
    if (!n) return -1;
#ifdef __CUDACC__
    constexpr uint32_t threads = 256;
    dim3 grid(1u + (n-1u)/threads, count);
    Panel* p = nullptr;
    uint16_t* v = nullptr;
    uint8_t* dst = nullptr;
    const size_t a = size_t(count) * sizeof(Panel), b = size_t(words) * sizeof(uint16_t);
    int status = int(cudaMalloc(reinterpret_cast<void**>(&p), a));
    if (!status) status = int(cudaMalloc(reinterpret_cast<void**>(&v), b));
    if (!status) status = int(cudaMalloc(reinterpret_cast<void**>(&dst), size));
    if (!status) status = int(cudaMemcpy(p, panels, a, cudaMemcpyHostToDevice));
    if (!status) status = int(cudaMemcpy(v, values, b, cudaMemcpyHostToDevice));
    if (!status) {
        apply<<<grid, threads>>>(p, v, dst);
        status = int(cudaGetLastError());
    }
    if (!status) status = int(cudaMemcpy(out, dst, size, cudaMemcpyDeviceToHost));
    void* buffers[] = {dst,v,p};
    for (void* ptr : buffers) {
        if (ptr) {
            int e = int(cudaFree(ptr));
            if (!status) status = e;
        }
    }
    return status;
#else
    for (uint32_t t = 0; t < count; ++t) {
        const Panel& x = panels[t];
        for (uint32_t i = 0; i < x.left * x.right; ++i)
            out[x.first + i] = match(x, values, i);
    }
    return 0;
#endif
}
