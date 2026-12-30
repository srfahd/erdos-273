// Compare a linked implementation of evaluate with direct uint64 sums.
#include <cstdio>
#include <random>
#include <vector>

int main() {
    using U = uint32_t;
    using Vec = std::vector<U>;
    constexpr U M = UINT32_MAX;
    uint64_t states = 0;
    auto compare = [&](U n, U stride, const Vec& ax, const Vec& threshold, const Vec& values) {
        const U rows = U(threshold.size()), cols = U(ax.size()/3);
        Vec result(n, M);
        const int e = evaluate(n, rows, cols, stride, ax.data(), threshold.data(),
                               values.data(), result.data());
        if (e) { std::fprintf(stderr, "evaluate returned %d\n", e); return false; }
        for (U s = 0; s < n; ++s) {
            U answer = 0;
            for (U r = 0; r < rows; ++r) {
                uint64_t sum = 0;
                for (size_t c = 0; c < ax.size(); c += 3) {
                    const uint64_t j = uint64_t(ax[c+2]) + (uint64_t(s) / ax[c]) % ax[c+1];
                    sum += values.at(size_t(r) * stride + size_t(j));
                }
                if (sum >= threshold[r]) { answer = r + 1; break; }
            }
            if (answer != result[s]) {
                std::fprintf(stderr, "state %u: expected %u, got %u\n", s, answer, result[s]);
                return false;
            }
        }
        states += n;
        return true;
    };
    if (evaluate(0, M, M, M, nullptr, nullptr, nullptr, nullptr)) return 1;
    if (!compare(6, 0, {}, {}, {}) || !compare(6, 0, {}, {1, M, 0, 0}, {}) ||
        !compare(7, 0, {}, {1, M}, {}) ||
        !compare(257, 2, {1, 2, 0, 1, 2, 0}, {M, 2, 0}, {M, 0, 1, 1, 0, 0}) ||
        !compare(255, 3, {M, M, 2}, {M, M}, {0, 0, M-1, 0, 0, 0}) ||
        !compare(256, 1, {1, 1, 0}, {0, 0}, {M, M})) return 1;
    U one = 1, result = 0;
    for (Vec invalid : {Vec{0,1,0}, Vec{1,0,0}, Vec{1,1,M}, Vec{1,M,1}})
        if (!evaluate(2, 1, 1, 2, invalid.data(), &one, &one, &result)) return 1;
    if (!evaluate(1, M, 1, M, &one, &one, &one, &result)) return 1;
    std::mt19937 gen(273);
    for (U cols = 1; cols <= 16; ++cols) {
        for (U trial = 0; trial < 16; ++trial) {
            const U rows = 1 + U(gen() % 20), n = 1 + U(gen() % 1100);
            Vec ax, threshold(rows);
            U stride = 0;
            for (U c = 0; c < cols; ++c) {
                const U radix = 1 + U(gen() % 31);
                ax.insert(ax.end(), {1 + U(gen() % 127), radix, stride});
                stride += radix + U(gen() % 3);
            }
            Vec values(size_t(rows) * stride);
            for (auto& v : values) v = trial % 2 ? U(gen()) : U(gen() % 97);
            for (auto& t : threshold) t = trial % 2 ? U(gen()) : U(gen() % (105 * cols));
            if (!compare(n, stride, ax, threshold, values)) return 1;
        }
    }
    std::printf("PASS: %llu states compared to uint64 sums\n", (unsigned long long)states);
}
