// rep : a page of numbered-looking rows that repeats exactly every 320 px goes down by 160 (#3077, first comment)
#include <cstdio>
#include <random>
#include <vector>
#include "core/ScrollTracker.h"
using namespace putgd::scroll;
int main() {
  const int w = 1280, H = 800, ph = 4000; int n = 0, right = 0, up = 0, other = 0, not_placed = 0;
  for (int seed = 0; seed < 20; ++seed) {
    std::mt19937 g(seed); std::vector<uint8_t> px(size_t(w) * ph * 4, 255); unsigned c[8]; int hue[8][40]; for (int i = 0; i < 8; ++i) { c[i] = g() & 0x3ff; for (int k = 0; k < 40; ++k) hue[i][k] = g() % 256; }
    for (int y = 0; y < ph; ++y) for (int x = 0; x < w; ++x) {
      const int r = (y / 40) % 8; uint8_t* p = &px[(size_t(y) * w + x) * 4]; const int bg = r % 2 ? 235 : 210; p[0] = p[1] = p[2] = bg;
      if (x >= 200 && x < 500) { const int v = c[r] >> ((x - 200) / 30) & 1 ? 0 : 255; p[0] = p[1] = p[2] = v; }
      if (x >= 600 && x < 1240) { p[0] = 79; p[1] = hue[r][(x - 600) / 16]; p[2] = 255 - p[1]; }
    }
    const auto at = [&](int y) { return FrameView{px.data() + size_t(y) * w * 4, w, H, std::ptrdiff_t(w) * 4}; };
    for (int y : {320, 360, 407, 480, 533}) for (int est : {166, 200, 240, 320, 400, 560}) {
      MemoryCanvas cv(w); ScrollTracker t(cv); t.addFrame(at(y)); const auto r = t.addFrame(at(y + 160), TrackerHint{true, est, est * 35 / 100 + 12});
      ++n; if (r.status != TrackStatus::Placed) ++not_placed; else if (r.position == 160) ++right; else if (r.position == -160) ++up; else ++other;
    }
  }
  std::printf("repeat 320, step 160: tries %d right %d placed 160 up %d elsewhere %d not placed %d\n", n, right, up, other, not_placed);
}
