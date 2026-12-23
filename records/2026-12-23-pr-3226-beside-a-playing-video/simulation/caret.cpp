// caret : auto-scroll captures of the page of #3152's first report (numbered rows of 21 px, thirteen black or white bars, a few words, 714 px tall, twice as wide as the text), with a caret, a small or a larger picture among the rows; nightly against the change
#include "nn/src/core/ScrollTracker.h"
#define putgd putgd_b
#include "pr/src/core/ScrollTracker.h"
#undef putgd
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
namespace A = putgd::scroll; namespace N = putgd_b::scroll;
constexpr int W = 1040, H = 714, R = 21, ROWS = 140;
static uint32_t hash(uint32_t x, uint32_t y, uint32_t s) { uint32_t h = x * 374761393u + y * 668265263u + s * 2246822519u; h = (h ^ (h >> 13)) * 1274126177u; return h ^ (h >> 16); }
static void fill(std::vector<uint32_t>& p, int w, int x0, int y0, int x1, int y1, uint32_t c) { for (int y = y0; y < y1; ++y) for (int x = x0; x < x1; ++x) p[size_t(y) * w + x] = c; }
int main(int, char** argv) {
  const int what = atoi(argv[1]); const char* names[] = {"nothing", "caret", "picture of 24 px", "picture of 96 px"}; int n = 0, ra = 0, rn = 0, wa = 0, wn = 0, warnA = 0, warnN = 0, better = 0, worse = 0;
  for (int seed = 0; seed < 8; ++seed) {
    std::vector<uint32_t> page(size_t(W) * R * ROWS, 0xffffffff);
    for (int i = 0; i < ROWS; ++i) { const int y = i * R; const auto glyph = [&](int x, uint32_t g) { for (int gy = 0; gy < 10; ++gy) for (int gx = 0; gx < 6; ++gx) if (hash(gx, gy, g) & 1) page[size_t(y + 5 + gy) * W + x + gx] = 0xff202020; };
      for (int d = 0, v = i; d < 3; ++d, v /= 10) glyph(30 - d * 8, 900 + v % 10);
      for (int b = 0; b < 13; ++b) fill(page, W, 48 + b * 14, y + 3, 60 + b * 14, y + 18, hash(i, b, seed + 40) & 1 ? 0xff000000 : 0xfff4f4f4);
      int x = 240; for (int w = 0; w < 5; ++w) { const uint32_t word = hash(i, w, seed) % 12; for (int l = 0; l < int(3 + word % 5); ++l, x += 8) glyph(x, 100 + word * 9 + l); x += 8; } }
    const int whole = R * ROWS, end = whole - H; std::vector<uint32_t> px(size_t(W) * H);
    for (int step : {63, 120, 210, 285, 286, 400, 420, 500}) for (int start = 0; start < 4; ++start) {
      A::MemoryCanvas ca(W); N::MemoryCanvas cn(W); A::ScrollTracker a(ca); N::ScrollTracker b(cn); int pos = 0, rest = 0;
      for (int i = 0; rest < 4; ++i) {
        int said = 0; if (i) { said = step; if (pos == end) { ++rest; if (rest > 1) said = 0; } pos = std::min(end, pos + step + (start * 7 % 5 - 2) * (i % 2)); }
        std::memcpy(px.data(), &page[size_t(pos) * W], px.size() * 4);
        for (int k = 0; k < 12; ++k) { const int row = 7 + k * 11 + start, size = what == 3 ? 96 : 24, x = what == 1 ? 300 : 430, y = row * R - pos; if (!what) break;
          if (what == 1) { if (k % 4 == start && (i / 4) % 2) for (int yy = std::max(0, y + 2); yy < std::min(H, y + 19); ++yy) px[size_t(yy) * W + x] = px[size_t(yy) * W + x + 1] = 0xff000000; }
          else if (k % 4 == start) for (int yy = std::max(0, y); yy < std::min(H, y + size); ++yy) for (int xx = 0; xx < size; ++xx) px[size_t(yy) * W + x + xx] = 0xff000000 | (hash(xx / 6, (yy - y) / 6, i * 31 + k) & 0xffffff); }
        A::TrackerHint ha{i > 0, said, int(0.35 * said) + 4}; N::TrackerHint hn{i > 0, said, int(0.35 * said) + 4}; ha.driven = hn.driven = true; if (!i) { ha = {}; hn = {}; }
        const auto* f = reinterpret_cast<const uint8_t*>(px.data()); a.addFrame({f, W, H, W * 4}, ha, i * 120); b.addFrame({f, W, H, W * 4}, hn, i * 120);
      }
      const auto* f = reinterpret_cast<const uint8_t*>(px.data()); const A::FrameView va{f, W, H, W * 4}; const N::FrameView vn{f, W, H, W * 4}; const bool ma = a.finish(&va).mismatched > 0, mn = b.finish(&vn).mismatched > 0;
      const auto judge = [&](const auto& c) { const long long from = c.top(), to = c.bottom(); const auto im = c.image(from, to); for (long long y = 0; y < to - from; ++y) { const long long at = from + y; if (at < 0 || at >= whole) return 2; for (int x = 0; x < 290; ++x) if (std::memcmp(&im[size_t(y * W + x) * 4], &page[size_t(at) * W + x], 3)) return 2; } return to - from == whole ? 0 : 1; };
      const int ja = judge(ca), jn = judge(cn); ++n; ra += !ja; rn += !jn; wa += ja == 2; wn += jn == 2; warnA += ja == 2 && ma; warnN += jn == 2 && mn; better += jn < ja; worse += jn > ja;
    }
  }
  printf("%s: %d captures; right %d nightly, %d change; wrong picture %d (warned %d) nightly, %d (warned %d) change; better %d worse %d\n", names[what], n, ra, rn, wa, warnA, wn, warnN, better, worse);
}
