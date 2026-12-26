// entries/carve-benchmarks/kostya/base64.cpp
// Upstream-aligned kostya/benchmarks/base64 in standalone ISO C++23.
// Verifies "hello" <-> "aGVsbG8=" and "world" <-> "d29ybGQ=", then encodes & decodes
// 131,072 bytes x 8,192 tries (exact upstream sums 1431666688 / 1073741824).

#include <array>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <vector>

namespace {

constexpr char B64_CHARS[] =
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";

constexpr size_t STR_SIZE = 131072;
constexpr int TRIES = 8192;

double monotonic_sec() {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return static_cast<double>(ts.tv_sec) + static_cast<double>(ts.tv_nsec) / 1e9;
}

void init_decode_table(int8_t tbl[256]) {
    for (size_t i = 0; i < 256; ++i) tbl[i] = -1;
    for (int c = 'A'; c <= 'Z'; ++c) tbl[static_cast<size_t>(c)] = static_cast<int8_t>(c - 'A');
    for (int c = 'a'; c <= 'z'; ++c) tbl[static_cast<size_t>(c)] = static_cast<int8_t>(c - 'a' + 26);
    for (int c = '0'; c <= '9'; ++c) tbl[static_cast<size_t>(c)] = static_cast<int8_t>(c - '0' + 52);
    tbl[static_cast<size_t>('+')] = 62;
    tbl[static_cast<size_t>('-')] = 62;
    tbl[static_cast<size_t>('/')] = 63;
    tbl[static_cast<size_t>('_')] = 63;
}

constexpr size_t encode_size(size_t size) { return (size * 4) / 3 + 6; }
constexpr size_t decode_size(size_t size) { return (size * 3) / 4 + 6; }

size_t b64_encode(char* output, const char* str, size_t size) {
    char* out = output;
    const size_t full = size - (size % 3);
    size_t i = 0;
    while (i < full) {
        const uint32_t n =
            (static_cast<uint32_t>(static_cast<unsigned char>(str[i])) << 16) |
            (static_cast<uint32_t>(static_cast<unsigned char>(str[i + 1])) << 8) |
            static_cast<uint32_t>(static_cast<unsigned char>(str[i + 2]));
        *out++ = B64_CHARS[(n >> 18) & 63];
        *out++ = B64_CHARS[(n >> 12) & 63];
        *out++ = B64_CHARS[(n >> 6) & 63];
        *out++ = B64_CHARS[n & 63];
        i += 3;
    }
    const size_t rem = size - full;
    if (rem == 1) {
        const uint32_t n = static_cast<uint32_t>(static_cast<unsigned char>(str[i])) << 16;
        *out++ = B64_CHARS[(n >> 18) & 63];
        *out++ = B64_CHARS[(n >> 12) & 63];
        *out++ = '=';
        *out++ = '=';
    } else if (rem == 2) {
        const uint32_t n =
            (static_cast<uint32_t>(static_cast<unsigned char>(str[i])) << 16) |
            (static_cast<uint32_t>(static_cast<unsigned char>(str[i + 1])) << 8);
        *out++ = B64_CHARS[(n >> 18) & 63];
        *out++ = B64_CHARS[(n >> 12) & 63];
        *out++ = B64_CHARS[(n >> 6) & 63];
        *out++ = '=';
    }
    *out = '\0';
    return static_cast<size_t>(out - output);
}

bool b64_decode(char* output, const char* str, size_t size,
                const int8_t tbl[256], size_t* out_size) {
    while (size > 0 && (str[size - 1] == '\n' || str[size - 1] == '\r' || str[size - 1] == '=')) {
        --size;
    }
    char* out = output;
    size_t i = 0;
    while (i + 4 <= size) {
        const int8_t a = tbl[static_cast<unsigned char>(str[i])];
        const int8_t b = tbl[static_cast<unsigned char>(str[i + 1])];
        const int8_t c = tbl[static_cast<unsigned char>(str[i + 2])];
        const int8_t d = tbl[static_cast<unsigned char>(str[i + 3])];
        if ((a | b | c | d) < 0) return false;
        *out++ = static_cast<char>((a << 2) | (b >> 4));
        *out++ = static_cast<char>((b << 4) | (c >> 2));
        *out++ = static_cast<char>((c << 6) | d);
        i += 4;
    }
    const size_t rem = size - i;
    if (rem == 2) {
        const int8_t a = tbl[static_cast<unsigned char>(str[i])];
        const int8_t b = tbl[static_cast<unsigned char>(str[i + 1])];
        if ((a | b) < 0) return false;
        *out++ = static_cast<char>((a << 2) | (b >> 4));
    } else if (rem == 3) {
        const int8_t a = tbl[static_cast<unsigned char>(str[i])];
        const int8_t b = tbl[static_cast<unsigned char>(str[i + 1])];
        const int8_t c = tbl[static_cast<unsigned char>(str[i + 2])];
        if ((a | b | c) < 0) return false;
        *out++ = static_cast<char>((a << 2) | (b >> 4));
        *out++ = static_cast<char>((b << 4) | (c >> 2));
    }
    *out = '\0';
    *out_size = static_cast<size_t>(out - output);
    return true;
}

void verify_fixture(const char* src, const char* dst, const int8_t tbl[256]) {
    const size_t src_len = strlen(src);
    const size_t dst_len = strlen(dst);
    std::vector<char> enc(encode_size(src_len), 0);
    const size_t enc_len = b64_encode(enc.data(), src, src_len);
    if (enc_len != dst_len || memcmp(enc.data(), dst, dst_len) != 0) {
        fprintf(stderr, "encode verify failed: %s != %s\n", enc.data(), dst);
        exit(1);
    }
    std::vector<char> dec(decode_size(dst_len), 0);
    size_t dec_len = 0;
    if (!b64_decode(dec.data(), dst, dst_len, tbl, &dec_len) ||
        dec_len != src_len || memcmp(dec.data(), src, src_len) != 0) {
        fprintf(stderr, "decode verify failed: %s != %s\n", dec.data(), src);
        exit(1);
    }
}

}  // namespace

int main() {
    int8_t tbl[256];
    init_decode_table(tbl);
    verify_fixture("hello", "aGVsbG8=", tbl);
    verify_fixture("world", "d29ybGQ=", tbl);

    std::vector<char> str(STR_SIZE, 'a');
    std::vector<char> str2(encode_size(STR_SIZE), 0);
    const size_t str2_size = b64_encode(str2.data(), str.data(), STR_SIZE);
    std::vector<char> str3(decode_size(str2_size), 0);
    size_t tmp_dec = 0;
    if (!b64_decode(str3.data(), str2.data(), str2_size, tbl, &tmp_dec)) {
        fprintf(stderr, "initial decode failed\n");
        return 1;
    }

    std::vector<char> enc_buf(encode_size(STR_SIZE), 0);
    const double t0 = monotonic_sec();
    int64_t s_encoded = 0;
    for (int i = 0; i < TRIES; ++i) {
        s_encoded += static_cast<int64_t>(b64_encode(enc_buf.data(), str.data(), STR_SIZE));
    }
    const double t1 = monotonic_sec();

    std::vector<char> dec_buf(decode_size(str2_size), 0);
    int64_t s_decoded = 0;
    for (int i = 0; i < TRIES; ++i) {
        size_t out_n = 0;
        if (!b64_decode(dec_buf.data(), str2.data(), str2_size, tbl, &out_n)) {
            fprintf(stderr, "decode failed\n");
            return 1;
        }
        s_decoded += static_cast<int64_t>(out_n);
    }
    const double t2 = monotonic_sec();

    printf("encode %.4s... to %.4s...: %lld, %.2f\n",
           str.data(), str2.data(), static_cast<long long>(s_encoded), t1 - t0);
    printf("decode %.4s... to %.4s...: %lld, %.2f\n",
           str2.data(), str3.data(), static_cast<long long>(s_decoded), t2 - t1);
    return 0;
}
