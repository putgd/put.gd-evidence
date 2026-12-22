// blank-pages SEED N TOP-SPEED : a person scrolls up and down pages of prose with blank parts of 64 to 330 rows, up to TOP-SPEED rows a frame, a frame every 16 ms
// (or 33). How many captures are the whole page and exact; how many frames wait.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <vector>
#include "core/ScrollTracker.h"
using namespace putgd::scroll;
int main(int argc, char** argv) {
  const int seed = std::atoi(argv[1]), N = std::atoi(argv[2]), top = std::atoi(argv[3]); constexpr int W = 800, H = 720, P = 6000; int whole = 0, exact = 0, held = 0, frames = 0, again = 0, off = 0, skipped = 0, wrong = 0; long long rows = 0, badAll = 0;
  for (int n = argc > 5 ? std::atoi(argv[5]) : 0; n < N; ++n) { const bool say = argc > 5; std::mt19937 rng(unsigned(seed * 1000 + n)); const auto r = [&](int a, int b) { return a + int(rng() % unsigned(b - a + 1)); };
    std::vector<uint8_t> page(size_t(W) * P * 4, 255); int y = r(0, 40);
    while (y < P) { if (r(0, 11) == 0) { y += r(64, 330); if (y < P - 1) { const int bar = r(3, 9); for (int k = 0; k < bar && y + k < P; ++k) for (int x = 40; x < 700; ++x) if (((unsigned(x / 5) * 2654435761u ^ unsigned(y) * 2246822519u) * 3266489917u >> 28) < 9) std::memset(&page[(size_t(y + k) * W + size_t(x)) * 4], 90, 3); y += bar + 8; } continue; } const int tall = r(9, 14), last = r(200, W - 40); for (int k = 0; k < tall && y + k < P; ++k) for (int x = 40; x < last; ++x) if (((unsigned(x / 3) * 2654435761u ^ unsigned(y * 37 + k / 2) * 2246822519u) * 3266489917u >> 28) < 6) std::memset(&page[(size_t(y + k) * W + size_t(x)) * 4], 40, 3); y += tall + r(6, 12); }
    MemoryCanvas canvas(W); TrackerOptions o; o.maxOutputRows = 30000; ScrollTracker t(canvas, o); const int first = r(0, 1) ? 0 : P - H; if (say) { int run = 0; for (int q = 0; q <= P; ++q) { bool white = q < P; for (int x = 0; white && x < W; ++x) white = page[(size_t(q) * W + size_t(x)) * 4] == 255; if (white) ++run; else { if (run >= 64) std::printf("  gap %d..%d\n", q - run, q); run = 0; } } } int at = first; long long ms = 0; const int every = r(0, 1) ? 16 : 33;
    const auto feed = [&](int yy) { const FrameView f{page.data() + size_t(yy) * W * 4, W, H, std::ptrdiff_t(W) * 4}; ms += every; ++frames; TrackResult res = t.addFrame(f, {}, ms); { if (say) std::printf("  %lld y %d: %s %s position %lld\n", ms, yy, toString(res.status), toString(res.reason), res.position + first); const bool h = !std::strcmp(toString(res.reason), "half_drawn"); held += h; skipped += !h && res.status == TrackStatus::Skipped; wrong += res.status == TrackStatus::Placed && res.position + first != yy; } return res; };
    feed(at); double v = 0; int away = 0; int dir = first ? -1 : 1; bool back = false; while (true) { const double want = r(0, 9) == 0 ? 0 : r(1, top); if (away > 0) --away; else if (r(0, 60) == 0) away = r(3, 8); v += ((away > 0 ? -dir : dir) * want - v) * 0.3; int next = at + int(v); next = std::max(0, std::min(P - H, next)); at = next; feed(at); if (at == 0 || at == P - H) v *= 0.5; if (dir < 0 ? at == 0 : at == P - H) { if (back) break; back = true; dir = -dir; } }
    // the page at rest: the frame is offered again if it waits
    TrackResult res; for (int k = 0; k < 10; ++k) { res = feed(at); } 
    t.finish(); const long long a = canvas.top(), b = canvas.bottom(); long long bad = 0; { const auto im = canvas.image(a, b); for (long long y2 = a; y2 < b; ++y2) { const long long q = y2 + first; if (q < 0 || q >= P) { bad += W; continue; } for (int x = 0; x < W; ++x) bad += std::memcmp(&im[(size_t(y2 - a) * W + size_t(x)) * 4], &page[(size_t(q) * W + size_t(x)) * 4], 3) != 0; } } badAll += bad; if (argc > 4) std::printf("%d rows %lld wrong pixels %lld\n", n, b - a, bad); whole += b - a == P; rows += b - a; bool same = a == -first && b - a == P; if (same) { const auto im = canvas.image(a, b); same = !std::memcmp(im.data(), page.data(), page.size()); } exact += same; off += res.position + first != at; }
  if (argc > 4) return 0;
  std::printf("up to %d rows a frame: %d captures, %d whole, %d exact, %d end at the wrong place, %lld rows; %d frames, %d placed wrong, %d skipped, %d held; %lld wrong pixels\n", top, N, whole, exact, off, rows, frames, wrong, skipped, held, badAll); }
