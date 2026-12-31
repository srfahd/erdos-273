#pragma once
#include <stdint.h>
#include <stddef.h>

struct Panel {
    uint32_t left, right, rows, first, offset;
};

static_assert(sizeof(Panel) == 5 * sizeof(uint32_t));

// Check offsets and bounds before using flat arrays on either device.
inline uint32_t check_layout(uint32_t count, uint32_t size, uint32_t words,
                            const Panel* p, const uint16_t* ranks, uint8_t* result) {
    if (!p || !ranks || !result || !count || count > 65535) return 0;
    uint64_t start = 0, pos = 0;
    uint32_t largest = 0;
    for (uint32_t t = 0; t < count; ++t) {
        const Panel& x = p[t];
        if (!x.rows || x.rows > 255 || !x.left || x.left > 65535 || !x.right ||
            x.first != start || x.offset != pos) return 0;
        uint64_t length = uint64_t(x.left) * x.right;
        start += length;
        pos += (uint64_t(x.left) + x.right) * x.rows;
        if (start > size || pos > words) return 0;
        if (length > largest) largest = uint32_t(length);
    }
    return start == size && pos == words ? largest : 0;
}
