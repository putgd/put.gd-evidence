// rep : right far steps on made-up pages that repeat; how nightly's placement and the warning come out
#include "core/ScrollTracker.h"
#include <cstdio>
#include <cstring>
#include <vector>
using namespace putgd::scroll;
struct Buf {
  int w = 0, h = 0;
  std::vector<uint8_t> px;
  FrameView view() const { return {px.data(), w, h, std::ptrdiff_t(w) * 4}; }
};

// Deterministic high-texture page (width x pageH, BGRx) with distinct row bands.
Buf makePage(int w, int pageH) {
  Buf b{w, pageH, std::vector<uint8_t>(size_t(w) * size_t(pageH) * 4, 240)};
  for (int y = 0; y < pageH; ++y) {
    uint8_t* row = b.px.data() + size_t(y) * size_t(w) * 4;
    const uint32_t rowHash = uint32_t(y / 6) * 2654435761u;
    for (int x = 0; x < w; ++x) {
      // Vary texture across columns and rows so every row band is unique.
      const uint32_t h = rowHash ^ (uint32_t(x / 4) * 2246822519u) ^ (uint32_t(y) * 3266489917u);
      const bool ink = ((y % 18) < 10) && ((h >> 17) & 3) == 0;
      const uint8_t v = ink ? uint8_t(30 + (h & 63)) : uint8_t(230 + ((y + x) & 15));
      row[x * 4 + 0] = v;
      row[x * 4 + 1] = ink ? uint8_t(20 + ((h >> 8) & 79)) : uint8_t(235);
      row[x * 4 + 2] = ink ? uint8_t(40 + ((h >> 16) & 95)) : uint8_t(240);
      row[x * 4 + 3] = 255;
    }
  }
  return b;
}


// real FILE W ROWS : one jump of more than half a screen on a real page, from many places, both ways, at three window heights
#include <cstdlib>
int main(int argc, char** argv) { const int w = atoi(argv[2]), rows = atoi(argv[3]); std::vector<uint8_t> px(size_t(w) * rows * 4); FILE* f = fopen(argv[1], "rb"); if (fread(px.data(), 1, px.size(), f) != px.size()) return 1;
  for (int h : {600, 855, 1000}) { int right = 0, warned = 0, other = 0, otherWarned = 0, refused = 0;
    for (int from = 0; from < rows; from += 97) for (double part : {.52, .55, .6, .65, .7, .75, .8, .85, .9}) for (int up = 0; up < 2; ++up) { const int step = int(h * part); if (from + step + h > rows) continue;
      MemoryCanvas c(w); ScrollTracker t(c); const auto view = [&](int y) { return FrameView{&px[size_t(y) * w * 4], w, h, w * 4}; };
      t.addFrame(view(up ? from + step : from), {}, 0); const TrackResult r = t.addFrame(view(up ? from : from + step), {}, 100); const int d = up ? -step : step, o = t.totals().orderUnsure;
      if (r.status != TrackStatus::Placed) { ++refused; continue; } if (r.offset != d) { ++other; otherWarned += o > 0; printf("WRONG h %d from %d step %d placed %d order %d\n", h, from, d, int(r.offset), o); continue; }
      ++right; warned += o > 0; if (o) printf("FALSE h %d from %d step %d\n", h, from, d); }
    printf("h %d: right %d, warned of them %d; wrong %d, warned of them %d; refused %d\n", h, right, warned, other, otherWarned, refused); } }
