// Integer cut screening for the mixed-radix placement grid.
// Build on macOS with clang++ -O3 -std=c++17 -fobjc-arc -dynamiclib metal.mm
//   -framework Foundation -framework Metal -o metal.dylib
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <limits>

namespace {
constexpr char source[] = R"MSL(
#include <metal_stdlib>
using namespace metal;

inline uint axis_address(uint s, device const uint *a) {
    return a[2] + (s / a[0]) % a[1];
}

kernel void cuts(constant uint4 &dims [[buffer(0)]],
                 device const uint *axis [[buffer(1)]],
                 device const uint *need [[buffer(2)]],
                 device const uint *gain [[buffer(3)]],
                 device uint *out [[buffer(4)]],
                 uint s [[thread_position_in_grid]]) {
    if (s >= dims.x) return;
    uint rows = dims.y, cols = dims.z, stride = dims.w;
    // Decode each of the usual axes just once, even with many candidate cuts.
    uint j[14];
    for (uint c = 0; c < min(14u, cols); ++c)
        j[c] = axis_address(s, axis + 3u*c);
    uint answer = 0;
    for (uint r = 0; r < rows; ++r) {
        uint t = need[r];
        for (uint c = 0; c < cols && t; ++c) {
            uint index = c < 14u ? j[c] : axis_address(s, axis + 3u*c);
            t -= min(t, gain[r*stride + index]);
        }
        if (t == 0) {
            answer = r + 1;
            break;
        }
    }
    out[s] = answer;
}
)MSL";

struct Pipeline {
    id<MTLDevice> device = nil;
    id<MTLCommandQueue> queue = nil;
    id<MTLComputePipelineState> state = nil;
    Pipeline() {
        device = MTLCreateSystemDefaultDevice();
        if (!device) return;
        queue = [device newCommandQueue];
        if (!queue) return;
        NSError *error = nil;
        auto library = [device newLibraryWithSource:[NSString stringWithUTF8String:source]
                                         options:nil error:&error];
        auto kernel = [library newFunctionWithName:@"cuts"];
        if (kernel) state = [device newComputePipelineStateWithFunction:kernel error:&error];
        if (!state && error) std::fprintf(stderr, "Metal cuts: %s\n",
                                           error.localizedDescription.UTF8String);
    }
};
} // namespace

// Return 0 on success. A nonzero status invalidates the entire output.
// 1 invalid argument, 2 index/size limit, 3 no device or pipeline,
// 4 allocation, 5 dispatch, 6 execution failure, 7 Objective-C exception.
// Inputs must have lengths 3*cols, rows, rows*stride and output length n.
extern "C" int evaluate(uint32_t n, uint32_t rows, uint32_t cols, uint32_t stride,
                        const uint32_t *axis, const uint32_t *need,
                        const uint32_t *gain, uint32_t *out) {
    if (n == 0) return 0;
    if (!out || (rows && !need)) return 1;
    if (!rows || !cols) {
        uint32_t answer = 0;
        if (cols == 0)
            for (uint32_t r = 0; r < rows; ++r)
                if (need[r] == 0) { answer = r + 1; break; }
        std::fill_n(out, n, answer);
        return 0;
    }
    if (!axis || !gain || !stride) return 1;
    constexpr uint64_t limit = std::numeric_limits<uint32_t>::max();
    if (uint64_t(rows)*stride > limit || uint64_t(cols)*3 > limit) return 2;
    for (uint32_t c = 0; c < cols; ++c) {
        const auto *a = axis + 3*c;
        if (!a[0] || !a[1] ||
            uint64_t(a[2]) + std::min(a[1]-1, (n-1)/a[0]) >= stride) return 1;
    }
    @autoreleasepool {
        @try {
            // C++ static initialization is synchronized even across ctypes callers.
            static const Pipeline p;
            if (!p.state) return 3;
            const size_t word = sizeof(uint32_t);
            const size_t nBytes = word*n, aBytes = word*3*cols;
            const size_t bBytes = word*rows, gBytes = word*rows*stride;
            if (std::max({nBytes, aBytes, bBytes, gBytes}) > p.device.maxBufferLength)
                return 2;
            auto opts = MTLResourceStorageModeShared;
            auto a = [p.device newBufferWithBytes:axis length:aBytes options:opts];
            auto b = [p.device newBufferWithBytes:need length:bBytes options:opts];
            auto g = [p.device newBufferWithBytes:gain length:gBytes options:opts];
            auto dst = [p.device newBufferWithLength:nBytes options:opts];
            if (!a || !b || !g || !dst) return 4;
            auto cmd = [p.queue commandBuffer];
            auto enc = [cmd computeCommandEncoder];
            if (!cmd || !enc) return 5;
            const uint32_t dims[] = {n, rows, cols, stride};
            [enc setComputePipelineState:p.state];
            [enc setBytes:dims length:sizeof(dims) atIndex:0];
            [enc setBuffer:a offset:0 atIndex:1];
            [enc setBuffer:b offset:0 atIndex:2];
            [enc setBuffer:g offset:0 atIndex:3];
            [enc setBuffer:dst offset:0 atIndex:4];
            const NSUInteger group = std::min<NSUInteger>(256, p.state.maxTotalThreadsPerThreadgroup);
            if (!group) return 5;
            [enc dispatchThreads:MTLSizeMake(n,1,1)
               threadsPerThreadgroup:MTLSizeMake(group,1,1)];
            [enc endEncoding];
            [cmd commit];
            [cmd waitUntilCompleted];
            if (cmd.status != MTLCommandBufferStatusCompleted) return 6;
            std::memcpy(out, dst.contents, nBytes);
            return 0;
        } @catch (NSException *exception) {
            std::fprintf(stderr, "Metal cuts: %s\n", exception.reason.UTF8String);
            return 7;
        }
    }
}

#ifdef EVALUATE_SELFTEST
#include "selftest.hpp"
#endif
