// half PAGE.bgra W ROWS LIST above|below|none SEEDS : a real capture's places, in which the first view after a jump (3 of 10) or a random other view (1 of 100)
// is half drawn: unpainted above (or below) a cut at 64..656 rows. Counts wrong places and what is wrong in the picture.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <random>
#include <string>
#include <vector>
#include "core/ScrollTracker.h"
using namespace putgd::scroll;
int main(int argc, char** argv) {
  const int w = std::atoi(argv[2]), rows = std::atoi(argv[3]), H = 720, seeds = std::atoi(argv[6]); const std::string how = argv[5];
  std::ifstream in(argv[1], std::ios::binary); const std::vector<uint8_t> page(std::istreambuf_iterator<char>(in), {});
  struct Line { long long at, y; }; std::vector<Line> lines; { std::ifstream list(argv[4]); Line l; std::string what; long long pos; while (list >> l.at >> l.y >> what >> pos) if (l.y >= 0) lines.push_back(l); }
  int half = 0, placed = 0, wrongPlace = 0, held = 0, exact = 0, above = 0, dirty = 0, shortBy = 0; long long badRows = 0;
  for (int s = 0; s < seeds; ++s) { std::mt19937 rng(s * 7919 + 17); MemoryCanvas canvas(w); TrackerOptions o; o.maxOutputRows = 30000; ScrollTracker t(canvas, o); std::vector<uint8_t> v(size_t(H) * w * 4); long long last = 0;
    for (const auto& [at, y] : lines) { const uint8_t* px = page.data() + size_t(y) * w * 4; const bool jump = std::llabs(y - last) > 200; const bool h = how != "none" && int(rng() % 100) < (jump ? 30 : 1); last = y;
      if (h) { std::memcpy(v.data(), px, v.size()); const int cut = 64 + int(rng() % 593); const bool top = how == "above"; for (int r = top ? 0 : cut; r < (top ? cut : H); ++r) for (int x = 0; x < w; ++x) { uint8_t* q = v.data() + (size_t(r) * w + x) * 4; q[0] = 160; q[1] = 25; q[2] = 194; q[3] = 255; } px = v.data(); }
      const TrackResult r = t.addFrame(FrameView{px, w, H, std::ptrdiff_t(w) * 4}, {}, at); held += !std::strcmp(toString(r.reason), "half_drawn"); half += h; if (r.status == TrackStatus::Placed) { placed += h; wrongPlace += r.position != y; } }
    t.finish(); const long long a = canvas.top(), b = canvas.bottom(); const auto im = canvas.image(a, b); int bad = 0;
    for (long long y = std::max(0ll, a); y < std::min<long long>(rows, b); ++y) { bool d = false; for (int x = 0; x < w && !d; ++x) d = std::memcmp(im.data() + (size_t(y - a) * w + x) * 4, page.data() + (size_t(y) * w + x) * 4, 3); bad += d; }
    exact += a == 0 && b == rows && !bad; above += a < 0 || b > rows; dirty += bad > 0; badRows += bad; shortBy += b < rows; }
  std::printf("%s %s: %d captures, %d exact, %d with rows outside the page, %d with wrong rows (%lld), %d short, half drawn %d placed %d, views placed wrong %d, held %d\n", argv[4], how.c_str(), seeds, exact, above, dirty, badRows, shortBy, half, placed, wrongPlace, held); }
