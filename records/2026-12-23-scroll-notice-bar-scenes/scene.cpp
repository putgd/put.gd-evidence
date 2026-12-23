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
int main() {
  constexpr int W = 900, H = 800, BAR = 72; const uint32_t G = 0xefeff0; int moved = 0;
  Buf page{W, 8000, std::vector<uint8_t>(size_t(W) * 8000 * 4, 255)}; box(page, 0, 0, 100, 8000, G);
  for (int n = 0; n * 18 < 8000; ++n) { text(page, 60, n * 18 + 4, std::to_string(n + 1), 0xa0a0a0); char l[80]; std::snprintf(l, 80, "%04d %x word %x", n, n * 40503u, n * 7919u); text(page, 110, n * 18 + 4, l, 0x202020); }
  for (int style = 0; style < 2; ++style) for (int info : {16, 40, 56}) for (int opens = 0; opens < 2; ++opens) for (int step : {36, 54, 126, 414, 486}) for (int with : {0, 1}) for (int back : {0, 1}) {
    MemoryCanvas canvas(W); ScrollTracker t(canvas); long long at = 0; int skipped = 0, off = 0, down = opens ? 0 : info;
    const auto show = [&] {
      Buf f{W, H, std::vector<uint8_t>(size_t(W) * H * 4, 255)}; box(f, 0, 0, W, down, 0xfff4c0); if (down) text(f, 30, down - 13, "Save password?", 0x303030);
      box(f, 0, down, W, down + BAR, G); text(f, 20, down + 10, "File  Edit  View  Go  Tools", 0x232629); text(f, 60, down + 32, "12  34", 0x232629); text(f, 110, down + 50, "notes  other", 0x232629); if (style) box(f, 0, down + BAR - 1, W, down + BAR, 0xc0c0c0);
      for (int y = down + BAR; y < H; ++y) std::memcpy(&f.px[size_t(y) * W * 4], &page.px[size_t(off + y - down - BAR) * W * 4], size_t(W) * 4);
      const auto r = t.addFrame({f.px.data(), W, H, W * 4}, {}, at += 100); skipped += r.status == TrackStatus::Skipped;
      if (std::getenv("ONE")) std::printf("  off %d bar at %d true %d | %s %s offset %d position %lld conf %.2f\n", off, down, off - (down - (opens ? 0 : info)), toString(r.status), toString(r.reason), r.offset, (long long)r.position, r.confidence); };
    if (const char* one = std::getenv("ONE")) { char me[80]; std::snprintf(me, 80, "%d %d %d %d %d %d", style, info, opens, step, with, back); if (std::string(me) != one) continue; }
    show(); for (int k = 0; k < 6; ++k) { off += step; show(); }
    const int to = opens ? info : 0; const int parts = with ? 4 : 1; for (int p = 1, from = down; p <= parts; ++p) { down = from + (to - from) * p / parts; show(); }
    for (int k = 0; k < 6; ++k) { off += back && k < 3 ? -step : step; show(); }
    const auto e = t.finish(); const auto p = canvas.image(e.top, e.bottom); const int top0 = BAR + (opens ? 0 : info); long wrong = 0; int lines = 0;
    for (long long r = std::max(0LL, top0 - e.top); r < e.bottom - e.top; ++r) { const long long q = r + e.top - top0; int n = 0; if (q >= 0 && q < 8000) for (int x = 0; x < W; ++x) n += std::abs(int(p[(r * W + x) * 4]) - int(page.px[(q * W + x) * 4])) > 16; wrong += n; lines += n > 0; }
    uint64_t h = 1469598103934665603ull; for (uint8_t v : p) h = (h ^ v) * 1099511628211ull;
    std::printf("bar %d info %d %s step %d eased %d back %d: %016llx height %lld skipped %d wrong %ld in %d\n", style, info, opens ? "opens" : "closes", step, with, back, (unsigned long long)h, (long long)(e.bottom - e.top), skipped, wrong, lines); ++moved;
  }
}
