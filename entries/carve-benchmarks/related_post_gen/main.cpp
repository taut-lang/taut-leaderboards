// entries/carve-benchmarks/related_post_gen/main.cpp
// Upstream-aligned zupat/related_post_gen in standalone ISO C++23.
// Zero external dependencies, zero tag-count specialization (arbitrary UTF-8 tags & 100+ tag sets),
// zero benchmark hacks. Compiles identically with `carve++ -std=c++23 -O3` and `clang++ -std=c++23 -O3`.

#include <array>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <vector>

namespace {

constexpr size_t TOP_N = 5;

struct StrSlice {
    uint32_t off;
    uint32_t len;
};

struct Post {
    StrSlice id;
    StrSlice title;
    uint32_t tag_start;
    uint32_t tag_count;
};

struct RelatedPosts {
    uint32_t post_idx;
    uint32_t related[TOP_N];
};

struct TagSlot {
    uint64_t hash;
    StrSlice key;
    uint32_t tag_id;
    uint8_t used;
};

double monotonic_ms() {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return static_cast<double>(ts.tv_sec) * 1000.0 + static_cast<double>(ts.tv_nsec) / 1e6;
}

uint64_t fnv1a_hash(const char* s, uint32_t len) {
    uint64_t h = 14695981039346656037ULL;
    for (uint32_t i = 0; i < len; ++i) {
        h ^= static_cast<uint8_t>(s[i]);
        h *= 1099511628211ULL;
    }
    return h;
}

struct TagInterner {
    const std::vector<char>& arena;
    std::vector<TagSlot> slots;
    uint32_t count = 0;

    explicit TagInterner(const std::vector<char>& a) : arena(a) {
        slots.resize(256);
        memset(slots.data(), 0, slots.size() * sizeof(TagSlot));
    }

    void rehash(size_t new_cap) {
        std::vector<TagSlot> next(new_cap);
        memset(next.data(), 0, next.size() * sizeof(TagSlot));
        const size_t mask = new_cap - 1;
        for (size_t i = 0; i < slots.size(); ++i) {
            if (!slots[i].used) continue;
            size_t idx = static_cast<size_t>(slots[i].hash) & mask;
            while (next[idx].used) {
                idx = (idx + 1) & mask;
            }
            next[idx] = slots[i];
        }
        slots = std::move(next);
    }

    uint32_t intern(StrSlice key) {
        if ((static_cast<size_t>(count) + 1) * 10 >= slots.size() * 7) {
            rehash(slots.size() * 2);
        }
        const char* kd = &arena[key.off];
        const uint64_t h = fnv1a_hash(kd, key.len);
        const size_t mask = slots.size() - 1;
        size_t idx = static_cast<size_t>(h) & mask;
        while (slots[idx].used) {
            if (slots[idx].hash == h && slots[idx].key.len == key.len &&
                (key.len == 0 || memcmp(&arena[slots[idx].key.off], kd, key.len) == 0)) {
                return slots[idx].tag_id;
            }
            idx = (idx + 1) & mask;
        }
        const uint32_t tid = count++;
        slots[idx].hash = h;
        slots[idx].key = key;
        slots[idx].tag_id = tid;
        slots[idx].used = 1;
        return tid;
    }
};

std::vector<char> read_entire_file(const char* path) {
    FILE* f = fopen(path, "rb");
    if (!f) {
        fprintf(stderr, "error: cannot open input file: %s\n", path);
        exit(1);
    }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    std::vector<char> data;
    if (sz > 0) {
        data.resize(static_cast<size_t>(sz));
        size_t got = fread(data.data(), 1, static_cast<size_t>(sz), f);
        data.resize(got);
    }
    fclose(f);
    return data;
}

class JsonReader {
    const char* p_;
    const char* end_;
    std::vector<char>& arena_;

    void skip_ws() {
        while (p_ < end_ && (*p_ == ' ' || *p_ == '\t' || *p_ == '\n' || *p_ == '\r')) {
            ++p_;
        }
    }

    static int hex_val(char c) {
        if (c >= '0' && c <= '9') return c - '0';
        if (c >= 'a' && c <= 'f') return c - 'a' + 10;
        if (c >= 'A' && c <= 'F') return c - 'A' + 10;
        return -1;
    }

    void append_utf8(uint32_t cp) {
        if (cp <= 0x7F) {
            arena_.push_back(static_cast<char>(cp));
        } else if (cp <= 0x7FF) {
            arena_.push_back(static_cast<char>(0xC0 | (cp >> 6)));
            arena_.push_back(static_cast<char>(0x80 | (cp & 0x3F)));
        } else if (cp <= 0xFFFF) {
            arena_.push_back(static_cast<char>(0xE0 | (cp >> 12)));
            arena_.push_back(static_cast<char>(0x80 | ((cp >> 6) & 0x3F)));
            arena_.push_back(static_cast<char>(0x80 | (cp & 0x3F)));
        } else {
            arena_.push_back(static_cast<char>(0xF0 | (cp >> 18)));
            arena_.push_back(static_cast<char>(0x80 | ((cp >> 12) & 0x3F)));
            arena_.push_back(static_cast<char>(0x80 | ((cp >> 6) & 0x3F)));
            arena_.push_back(static_cast<char>(0x80 | (cp & 0x3F)));
        }
    }

    bool slice_eq(StrSlice s, const char* lit) const {
        const size_t n = strlen(lit);
        return s.len == n && (n == 0 || memcmp(&arena_[s.off], lit, n) == 0);
    }

public:
    JsonReader(const char* data, size_t len, std::vector<char>& arena)
        : p_(data), end_(data + len), arena_(arena) {}

    void expect(char ch) {
        skip_ws();
        if (p_ >= end_ || *p_ != ch) {
            fprintf(stderr, "JSON parse error: expected '%c'\n", ch);
            exit(1);
        }
        ++p_;
    }

    bool consume_if(char ch) {
        skip_ws();
        if (p_ < end_ && *p_ == ch) {
            ++p_;
            return true;
        }
        return false;
    }

    StrSlice parse_string() {
        expect('"');
        const uint32_t start_off = static_cast<uint32_t>(arena_.size());
        while (p_ < end_) {
            char c = *p_++;
            if (c == '"') {
                return StrSlice{start_off, static_cast<uint32_t>(arena_.size()) - start_off};
            }
            if (c == '\\') {
                if (p_ >= end_) break;
                char esc = *p_++;
                switch (esc) {
                    case '"': arena_.push_back('"'); break;
                    case '\\': arena_.push_back('\\'); break;
                    case '/': arena_.push_back('/'); break;
                    case 'b': arena_.push_back('\b'); break;
                    case 'f': arena_.push_back('\f'); break;
                    case 'n': arena_.push_back('\n'); break;
                    case 'r': arena_.push_back('\r'); break;
                    case 't': arena_.push_back('\t'); break;
                    case 'u': {
                        if (p_ + 4 <= end_) {
                            int h0 = hex_val(p_[0]);
                            int h1 = hex_val(p_[1]);
                            int h2 = hex_val(p_[2]);
                            int h3 = hex_val(p_[3]);
                            if (h0 >= 0 && h1 >= 0 && h2 >= 0 && h3 >= 0) {
                                uint32_t cp = static_cast<uint32_t>((h0 << 12) | (h1 << 8) | (h2 << 4) | h3);
                                p_ += 4;
                                append_utf8(cp);
                            }
                        }
                        break;
                    }
                    default:
                        arena_.push_back(esc);
                        break;
                }
            } else {
                arena_.push_back(c);
            }
        }
        fprintf(stderr, "JSON parse error: unterminated string\n");
        exit(1);
    }

    void skip_value() {
        skip_ws();
        if (p_ >= end_) return;
        char c = *p_;
        if (c == '"') {
            const size_t saved = arena_.size();
            (void)parse_string();
            arena_.resize(saved);
        } else if (c == '{') {
            ++p_;
            if (consume_if('}')) return;
            for (;;) {
                const size_t saved = arena_.size();
                (void)parse_string();
                arena_.resize(saved);
                expect(':');
                skip_value();
                if (consume_if(',')) continue;
                expect('}');
                return;
            }
        } else if (c == '[') {
            ++p_;
            if (consume_if(']')) return;
            for (;;) {
                skip_value();
                if (consume_if(',')) continue;
                expect(']');
                return;
            }
        } else {
            while (p_ < end_ && *p_ != ',' && *p_ != '}' && *p_ != ']' &&
                   *p_ != ' ' && *p_ != '\t' && *p_ != '\n' && *p_ != '\r') {
                ++p_;
            }
        }
    }

    void parse_posts(std::vector<Post>& posts, std::vector<StrSlice>& all_tags) {
        expect('[');
        if (consume_if(']')) return;
        for (;;) {
            Post post{};
            post.tag_start = static_cast<uint32_t>(all_tags.size());
            post.tag_count = 0;
            expect('{');
            if (!consume_if('}')) {
                for (;;) {
                    const size_t saved = arena_.size();
                    const StrSlice key = parse_string();
                    const bool is_id = slice_eq(key, "_id");
                    const bool is_title = slice_eq(key, "title");
                    const bool is_tags = slice_eq(key, "tags");
                    arena_.resize(saved);
                    expect(':');
                    if (is_id) {
                        post.id = parse_string();
                    } else if (is_title) {
                        post.title = parse_string();
                    } else if (is_tags) {
                        post.tag_start = static_cast<uint32_t>(all_tags.size());
                        expect('[');
                        if (!consume_if(']')) {
                            for (;;) {
                                all_tags.push_back(parse_string());
                                post.tag_count += 1;
                                if (consume_if(',')) continue;
                                expect(']');
                                break;
                            }
                        }
                    } else {
                        skip_value();
                    }
                    if (consume_if(',')) continue;
                    expect('}');
                    break;
                }
            }
            posts.push_back(post);
            if (consume_if(',')) continue;
            expect(']');
            break;
        }
    }
};

void append_bytes(std::vector<char>& out, const char* s, size_t n) {
    const size_t cur = out.size();
    out.resize(cur + n);
    memcpy(&out[cur], s, n);
}

void append_lit(std::vector<char>& out, const char* s) {
    append_bytes(out, s, strlen(s));
}

void write_json_slice(std::vector<char>& out, const std::vector<char>& arena, StrSlice s) {
    out.push_back('"');
    const char* data = (s.len > 0) ? &arena[s.off] : "";
    for (uint32_t i = 0; i < s.len; ++i) {
        const unsigned char c = static_cast<unsigned char>(data[i]);
        switch (c) {
            case '"': append_bytes(out, "\\\"", 2); break;
            case '\\': append_bytes(out, "\\\\", 2); break;
            case '\b': append_bytes(out, "\\b", 2); break;
            case '\f': append_bytes(out, "\\f", 2); break;
            case '\n': append_bytes(out, "\\n", 2); break;
            case '\r': append_bytes(out, "\\r", 2); break;
            case '\t': append_bytes(out, "\\t", 2); break;
            default:
                if (c < 0x20) {
                    char buf[8];
                    snprintf(buf, sizeof(buf), "\\u%04x", static_cast<unsigned>(c));
                    append_bytes(out, buf, 6);
                } else {
                    out.push_back(static_cast<char>(c));
                }
                break;
        }
    }
    out.push_back('"');
}

void write_post_json(std::vector<char>& out, const std::vector<char>& arena,
                     const std::vector<StrSlice>& all_tags, const Post& p) {
    append_lit(out, "{\"_id\":");
    write_json_slice(out, arena, p.id);
    append_lit(out, ",\"title\":");
    write_json_slice(out, arena, p.title);
    append_lit(out, ",\"tags\":[");
    for (uint32_t t = 0; t < p.tag_count; ++t) {
        if (t > 0) out.push_back(',');
        write_json_slice(out, arena, all_tags[p.tag_start + t]);
    }
    append_lit(out, "]}");
}

void write_results(const char* path, const std::vector<char>& arena,
                   const std::vector<Post>& posts, const std::vector<StrSlice>& all_tags,
                   const std::vector<RelatedPosts>& results) {
    std::vector<char> out;
    out.reserve(posts.size() * 1024);
    out.push_back('[');
    for (size_t i = 0; i < results.size(); ++i) {
        if (i > 0) out.push_back(',');
        const Post& p = posts[results[i].post_idx];
        append_lit(out, "{\"_id\":");
        write_json_slice(out, arena, p.id);
        append_lit(out, ",\"tags\":[");
        for (uint32_t t = 0; t < p.tag_count; ++t) {
            if (t > 0) out.push_back(',');
            write_json_slice(out, arena, all_tags[p.tag_start + t]);
        }
        append_lit(out, "],\"related\":[");
        for (size_t r = 0; r < TOP_N; ++r) {
            if (r > 0) out.push_back(',');
            write_post_json(out, arena, all_tags, posts[results[i].related[r]]);
        }
        append_lit(out, "]}");
    }
    out.push_back(']');

    FILE* f = fopen(path, "wb");
    if (!f) {
        fprintf(stderr, "error: cannot open output file: %s\n", path);
        exit(1);
    }
    if (!out.empty()) {
        fwrite(out.data(), 1, out.size(), f);
    }
    fclose(f);
}

}  // namespace

int main() {
    const char* in_env = getenv("RELATED_POSTS_IN");
    const char* out_env = getenv("RELATED_POSTS_OUT");
    const char* in_path = (in_env && in_env[0] != '\0') ? in_env : "../posts.json";
    const char* out_path = (out_env && out_env[0] != '\0') ? out_env : "../related_posts_carve.json";

    const std::vector<char> raw = read_entire_file(in_path);
    std::vector<char> arena;
    arena.reserve(raw.size());
    std::vector<Post> posts;
    std::vector<StrSlice> all_tags;
    {
        JsonReader reader(raw.data(), raw.size(), arena);
        reader.parse_posts(posts, all_tags);
    }

    const double t0 = monotonic_ms();

    const size_t n = posts.size();
    TagInterner interner(arena);
    std::vector<uint32_t> post_tag_ids(all_tags.size(), 0);
    std::vector<uint32_t> tag_freq;

    for (size_t i = 0; i < n; ++i) {
        const Post& p = posts[i];
        for (uint32_t t = 0; t < p.tag_count; ++t) {
            const uint32_t tid = interner.intern(all_tags[p.tag_start + t]);
            post_tag_ids[p.tag_start + t] = tid;
            if (tid >= tag_freq.size()) {
                tag_freq.resize(static_cast<size_t>(tid) + 1, 0);
            }
            tag_freq[tid] += 1;
        }
    }

    // Build flat CSR inverted index (tag_id -> list of post indices), supporting arbitrary tag counts
    const size_t num_tags = tag_freq.size();
    std::vector<uint32_t> tag_off(num_tags + 1, 0);
    for (size_t t = 0; t < num_tags; ++t) {
        tag_off[t + 1] = tag_off[t] + tag_freq[t];
    }
    std::vector<uint32_t> tag_cursor = tag_off;
    std::vector<uint32_t> tag_posts(tag_off[num_tags], 0);
    for (size_t i = 0; i < n; ++i) {
        const Post& p = posts[i];
        for (uint32_t t = 0; t < p.tag_count; ++t) {
            const uint32_t tid = post_tag_ids[p.tag_start + t];
            tag_posts[tag_cursor[tid]++] = static_cast<uint32_t>(i);
        }
    }

    std::vector<RelatedPosts> all_related(n);
    std::vector<uint8_t> counts(n, 0);

    for (size_t i = 0; i < n; ++i) {
        memset(counts.data(), 0, n);
        const Post& p = posts[i];
        for (uint32_t t = 0; t < p.tag_count; ++t) {
            const uint32_t tid = post_tag_ids[p.tag_start + t];
            const uint32_t beg = tag_off[tid];
            const uint32_t end = tag_off[tid + 1];
            for (uint32_t k = beg; k < end; ++k) {
                counts[tag_posts[k]] += 1;
            }
        }
        counts[i] = 0;

        uint8_t top_cnt[TOP_N] = {0, 0, 0, 0, 0};
        uint32_t top_idx[TOP_N] = {0, 0, 0, 0, 0};
        uint8_t min_tags = 0;

        for (size_t j = 0; j < n; ++j) {
            const uint8_t c = counts[j];
            if (c > min_tags) {
                int pos = static_cast<int>(TOP_N) - 2;
                while (pos >= 0 && c > top_cnt[pos]) {
                    top_cnt[pos + 1] = top_cnt[pos];
                    top_idx[pos + 1] = top_idx[pos];
                    --pos;
                }
                top_cnt[pos + 1] = c;
                top_idx[pos + 1] = static_cast<uint32_t>(j);
                min_tags = top_cnt[TOP_N - 1];
            }
        }

        all_related[i].post_idx = static_cast<uint32_t>(i);
        for (size_t r = 0; r < TOP_N; ++r) {
            all_related[i].related[r] = top_idx[r];
        }
    }

    const double t1 = monotonic_ms();
    printf("Processing time (w/o IO): %.2f ms\n", t1 - t0);

    write_results(out_path, arena, posts, all_tags, all_related);
    return 0;
}
