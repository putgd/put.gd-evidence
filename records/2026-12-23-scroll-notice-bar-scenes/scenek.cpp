// scene: a window with a grey bar on top, a page with a number strip on the same grey, and an info bar that opens or closes above both while the page scrolls.
// One line per variant: a hash of the saved picture, its height, and how many frames were skipped.
#include "core/ScrollTracker.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
using namespace putgd::scroll;
struct Buf { int w, h; std::vector<uint8_t> px; };
void box(Buf& b, int x0, int y0, int x1, int y1, uint32_t rgb) { for (int y = std::max(0, y0); y < std::min(b.h, y1); ++y) for (int x = x0; x < x1; ++x) for (int c = 0; c < 3; ++c) b.px[(size_t(y) * b.w + x) * 4 + c] = uint8_t(rgb >> (8 * c)); }
void text(Buf& b, int x, int y, const std::string& s, uint32_t rgb) { for (size_t k = 0; k < s.size(); ++k) for (int row = 0; s[k] != ' ' && row < 11; row += 2) for (int c = 0; c < 3; ++c) { uint32_t v = (uint32_t(uint8_t(s[k])) * 16u + uint32_t(row / 2)) * 2654435761u; v = (v ^ (v >> 15)) * 2246822519u; const int l = x + int(k) * 8 + c * 2; if ((v >> (20 + c)) & 1u) box(b, l, y + row, l + 2, y + row + 2, rgb); } }
#include <random>
constexpr int kStart = 200;
int main(int argc, char** argv) {
  constexpr int W = 900, H = 800, BAR = 72; const uint32_t G = 0xefeff0; int moved = 0;
  Buf page{W, 8000, std::vector<uint8_t>(size_t(W) * 8000 * 4, 255)}; if (!std::getenv("PLAIN")) box(page, 0, 0, 100, 8000, G);
  for (int n = 0; n * 18 < 8000; ++n) { text(page, 60, n * 18 + 4, std::to_string(n + 1), 0xa0a0a0); char l[80]; std::snprintf(l, 80, "%04d %x word %x", n, n * 40503u, n * 7919u); text(page, 110, n * 18 + 4, l, 0x202020); }
  const int seed0 = argc > 1 ? std::atoi(argv[1]) : 0, seeds = argc > 2 ? std::atoi(argv[2]) : 100; const bool hint = argc > 3;
  for (int seed = seed0; seed < seed0 + seeds; ++seed) { std::mt19937 g(seed); const auto pick = [&](int a, int b) { return a + int(g() % unsigned(b - a + 1)); };
    const int style = pick(0, 1), opens = pick(0, 4), info = opens >= 2 ? 0 : pick(20, 64), parts = pick(1, 4), big = pick(0, 1), same = 18 * (big ? pick(14, 28) : pick(2, 13)); if (std::getenv("LONG") && !big) continue;
    MemoryCanvas canvas(W); ScrollTracker t(canvas); long long at = 0; long long was = 0; int skipped = 0, off = kStart, down = opens == 0 ? info : 0; const int down0 = down; int bad = 0;
    bool changed = false; const auto show = [&] {
      Buf f{W, H, std::vector<uint8_t>(size_t(W) * H * 4, 255)}; box(f, 0, 0, W, down, 0xfff4c0); if (down) text(f, 30, down - 13, "Save password?", 0x303030);
      box(f, 0, down, W, down + BAR, G); text(f, 20, down + 10, "File  Edit  View  Go  Tools", 0x232629); text(f, 60, down + 32, "12  34", 0x232629); text(f, 110, down + 50, "notes  other", 0x232629); if (style) box(f, 0, down + BAR - 1, W, down + BAR, 0xc0c0c0);
      for (int y = opens == 3 && changed ? 0 : down + BAR; y < H; ++y) std::memcpy(&f.px[size_t(y) * W * 4], &page.px[size_t(off + y - down - BAR) * W * 4], size_t(W) * 4);
      if (std::getenv("TWO")) { box(f, 700, down + BAR + 40, 860, down + BAR + 120, 0x305070); text(f, 716, down + BAR + 60, "Contents", 0xffffff); text(f, 716, down + BAR + 90, "Search", 0xffffff); }
      if (opens == 4 && changed) { box(f, 0, H - 64, W, H, G); text(f, 40, H - 50, "We use cookies on this page", 0x232629); text(f, 640, H - 30, "Accept", 0x232629); }
      const long long now = off - kStart - (down - down0); TrackerHint hh; if (hint && at) { hh.known = true; hh.offset = int(now - was); hh.uncertainty = int(0.35 * std::abs(hh.offset)) + 4; hh.driven = true; }
      const auto r = t.addFrame({f.px.data(), W, H, W * 4}, hh, at += 100); was = now; bad += r.status != TrackStatus::Skipped && r.position != now; skipped += r.status == TrackStatus::Skipped;
    };
    const auto go = [&] { off += same; };
    show(); for (int k = 0; k < 6; ++k) { go(); show(); }
    changed = true; if (opens < 2) { const int to = opens ? info : 0, from = down; for (int p = 1; p <= parts; ++p) { down = from + (to - from) * p / parts; show(); } }
    for (int k = 0; k < 6; ++k) { go(); show(); }
    const auto e = t.finish(); const auto p = canvas.image(e.top, e.bottom); const int top0 = BAR + down0; long wrong = 0; int lines = 0;
    for (long long r = std::max(0LL, top0 - e.top); r < e.bottom - e.top; ++r) { const long long q = r + e.top - top0 + kStart; int n = 0; if (q >= 0 && q < 8000) for (int x = 0; x < W; ++x) n += std::abs(int(p[(r * W + x) * 4]) - int(page.px[(q * W + x) * 4])) > 16; wrong += n; lines += n > 0; }
    uint64_t h = 1469598103934665603ull; for (uint8_t v : p) h = (h ^ v) * 1099511628211ull;
    std::printf("%d kind %d big %d info %d: height %lld true %d skipped %d wrongplace %d wrong %ld\n", seed, opens, big, info, (long long)(e.bottom - e.top), H + off - kStart - (down - down0), skipped, bad, wrong);
  }
}
