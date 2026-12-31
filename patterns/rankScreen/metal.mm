// Metal implementation of exact rank comparisons on all domains in a table.
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include "layout.hpp"
#include <algorithm>
#include <cstdio>
#include <cstring>

namespace {
constexpr char source[] = R"MSL(
#include <metal_stdlib>
using namespace metal;
struct Panel {
    uint left, right, rows, first, offset;
};

kernel void cuts(device const Panel *panels [[buffer(0)]],
                 device const ushort *values [[buffer(1)]],
                 device uchar *out [[buffer(2)]],
                 uint2 xy [[thread_position_in_grid]]) {
    Panel p = panels[xy.y];
    if (xy.x >= p.left * p.right) return;
    uint a = p.offset + xy.x % p.left;
    uint b = p.offset + p.left + xy.x / p.left;
    uchar result = 0;
    for (uint r = 0; r < p.rows; ++r) {
        if (values[a] < values[b]) {
            result = uchar(r + 1);
            break;
        }
        a += p.left + p.right;
        b += p.left + p.right;
    }
    out[p.first + xy.x] = result;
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

extern "C" int rankscreen(uint32_t count, uint32_t size, uint32_t words,
                         const Panel* panels, const uint16_t* values, uint8_t* out) {
    const uint32_t n = check_layout(count, size, words, panels, values, out);
    if (!n) return -1;
    @autoreleasepool {
        @try {
            static const Pipeline p;
            if (!p.state) return 1;
            const size_t a = size_t(count) * sizeof(Panel), b = size_t(words) * sizeof(uint16_t);
            if (std::max({a,b,size_t(size)}) > p.device.maxBufferLength) return 2;
            auto opts = MTLResourceStorageModeShared;
            auto x = [p.device newBufferWithBytes:panels length:a options:opts];
            auto y = [p.device newBufferWithBytes:values length:b options:opts];
            auto z = [p.device newBufferWithLength:size options:opts];
            if (!x || !y || !z) return 3;
            auto cmd = [p.queue commandBuffer];
            auto enc = [cmd computeCommandEncoder];
            if (!cmd || !enc) return 4;
            [enc setComputePipelineState:p.state];
            [enc setBuffer:x offset:0 atIndex:0];
            [enc setBuffer:y offset:0 atIndex:1];
            [enc setBuffer:z offset:0 atIndex:2];
            NSUInteger group = std::min<NSUInteger>(256, p.state.maxTotalThreadsPerThreadgroup);
            if (!group) return 5;
            [enc dispatchThreads:MTLSizeMake(n,count,1)
               threadsPerThreadgroup:MTLSizeMake(group,1,1)];
            [enc endEncoding];
            [cmd commit];
            [cmd waitUntilCompleted];
            if (cmd.status != MTLCommandBufferStatusCompleted) return 6;
            std::memcpy(out, z.contents, size);
            return 0;
        } @catch (NSException *exception) {
            std::fprintf(stderr,"Metal exception: %s\n",exception.reason.UTF8String);
            return 7;
        }
    }
}
