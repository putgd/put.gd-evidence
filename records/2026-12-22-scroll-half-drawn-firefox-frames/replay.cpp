// p37 PAGE.bgra W ROWS LIST TORN.bgra [HOLD ms] : plays a logged capture again (a line of LIST: time, true row, what the log says, the log's
// position; true row -1000-k is frame k of TORN). Says which half-drawn frames got into the picture and how the picture differs from the page.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <string>
#include <vector>
#include "core/ScrollTracker.h"
using namespace putgd::scroll;
int main(int argc, char** argv) {
  const int w = std::atoi(argv[2]), rows = std::atoi(argv[3]), H = 720; const auto read = [](const char* p) { std::ifstream in(p, std::ios::binary); return std::vector<uint8_t>(std::istreambuf_iterator<char>(in), {}); };
  const std::vector<uint8_t> page = read(argv[1]), torn = read(argv[5]); const long long hold = argc > 6 ? std::atoll(argv[6]) : 0;
  MemoryCanvas canvas(w); TrackerOptions o; o.maxOutputRows = 30000; ScrollTracker t(canvas, o);
  struct Line { long long at, y; }; std::vector<Line> lines; { std::ifstream list(argv[4]); Line l; std::string what; long long pos; while (list >> l.at >> l.y >> what >> pos) lines.push_back(l); }
  int n = 0, left = 0, half = 0, halfPlaced = 0, wrong = 0, held = 0, again = 0;
  for (size_t i = 0; i < lines.size(); ++i) { const auto [at, y] = lines[i]; const uint8_t* px = y >= 0 && y + H <= rows ? page.data() + size_t(y) * w * 4 : nullptr; const bool h = y <= -1000; if (h && size_t(-1000 - y + 1) * H * w * 4 <= torn.size()) px = torn.data() + size_t(-1000 - y) * H * w * 4; if (!px) { ++left; continue; }
    const FrameView f{px, w, H, std::ptrdiff_t(w) * 4}; TrackResult r = t.addFrame(f, {}, at); ++n; const bool wait = !std::strcmp(toString(r.reason), "half_drawn"); held += wait;
    if (wait && hold && (i + 1 == lines.size() || lines[i + 1].at - at > hold)) { t.expire(at + hold); ++again; }
    half += h; if (h) std::printf("  half drawn at %lld (line %zu): %s %s, offset %d position %lld\n", at, i + 1, toString(r.status), toString(r.reason), r.offset, r.position);
    halfPlaced += h && r.status == TrackStatus::Placed; if (!h && r.status == TrackStatus::Placed && r.position != y && wrong++ < 5) std::printf("  at %lld (line %zu) the page is at %lld, placed at %lld\n", at, i + 1, y, r.position); }
  t.finish(); const long long top = canvas.top(), bottom = canvas.bottom(); const auto im = canvas.image(top, bottom); long long bad = 0; long long badRows = 0;
  for (long long y = std::max(0ll, top); y < std::min<long long>(rows, bottom); ++y) { const uint8_t *a = im.data() + size_t(y - top) * w * 4, *b = page.data() + size_t(y) * w * 4; int d = 0; for (int x = 0; x < w; ++x) d += std::memcmp(a + x * 4, b + x * 4, 3) != 0; bad += d; badRows += d > 0; }
  std::printf("%s: %d frames (%d left out), %d half drawn of which %d placed, %d others placed wrong, held %d offered again %d, picture %lld..%lld: %lld rows above the page, %lld wrong pixels in %lld rows\n", argv[4], n, left, half, halfPlaced, wrong, held, again, top, bottom, std::max(0ll, -top), bad, badRows); }
