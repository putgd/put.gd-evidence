// mdn PAGE.raw STEPS.txt FIRST LAST FRAMES : a page whose header and side bars stick at row 90, scrolled as in STEPS (time, row), other phases
#include <algorithm>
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
  std::ifstream s(argv[1], std::ios::binary); int w, ph; s >> w >> ph; s.get(); std::vector<uint8_t> px(size_t(w) * ph * 4); s.read((char*)px.data(), px.size());
  std::vector<std::vector<std::pair<double, double>>> runs; std::ifstream in(argv[2]); std::string l;
  while (std::getline(in, l)) { if (l[0] == '#') { runs.emplace_back(); continue; } double t, y; std::sscanf(l.c_str(), "%lf %lf", &t, &y); runs.back().push_back({t, y}); }
  const int H = 860, S = 90, L = 338, R = 1160, head = 38, frames = std::atoi(argv[5]), lose = std::atoi(argv[6]); std::vector<uint8_t> f(size_t(w) * H * 4);
  for (int seed = std::atoi(argv[3]); seed < std::atoi(argv[4]); ++seed) {
    std::mt19937 g(seed); const auto& run = runs[size_t(seed) % runs.size()];
    MemoryCanvas canvas(w); TrackerOptions o; o.maxOutputRows = 60000; ScrollTracker t(canvas, o);
    double at = run[0].first; size_t k = 0; int wrong = 0, skipped = 0, still = 0, first = -1, prev = -1; std::string trace;
    const double phase = std::uniform_real_distribution<>(0, 26)(g);
    for (int n = 0; n < frames; ++n, at += 26.6 + std::uniform_real_distribution<>(-3, 3)(g) + (g() % 12 == 0 ? 26.6 : 0)) {
      const double q = at + (n ? phase : 0); while (k + 1 < run.size() && run[k + 1].first <= q) ++k;
      double y = run[k].second; if (k + 1 < run.size() && run[k + 1].first - run[k].first < 60) y += (run[k + 1].second - y) * (q - run[k].first) / (run[k + 1].first - run[k].first);
      const int Y = std::clamp(int(std::lround(y)), 0, ph - H);
      for (int r = 0; r < H; ++r) {
        uint8_t* d = &f[size_t(r) * w * 4]; const uint8_t* mv = &px[size_t(Y + r) * w * 4]; std::memcpy(d, mv, size_t(w) * 4);
        if (Y > S) { const uint8_t* fx = &px[size_t(S + r) * w * 4]; if (r < head) std::memcpy(d, fx, size_t(w) * 4); else { std::memcpy(d, fx, size_t(L) * 4); std::memcpy(d + R * 4, fx + R * 4, size_t(w - R) * 4); } }
      }
      const TrackResult r = t.addFrame(FrameView{f.data(), w, H, std::ptrdiff_t(w) * 4}, {}, (long long)q);
      std::printf("F %d %d %s %d %lld %.4f\n", n, Y, toString(r.status), r.offset, r.position, r.confidence);
      const bool bad = r.status != TrackStatus::Skipped && r.position != Y;
      if (r.status == TrackStatus::Skipped) ++skipped; if (bad) { ++wrong; if (first < 0) { first = n; char b[160]; std::snprintf(b, sizeof b, "first at frame %d: page %d->%d, %s d=%d pos=%lld conf %.2f", n, prev, Y, toString(r.status), r.offset, r.position, r.confidence); trace = b; } }
      if (r.status == TrackStatus::NoMovement && Y != prev) ++still;
      if (n + 1 == frames || k + 1 == run.size()) { t.finish(); std::printf("%d %s wrong %d skipped %d moved-but-still %d image %lld..%lld page %d  %s\n", seed, canvas.bottom() == Y + H || (wrong == 0 && r.position == Y) ? "OK" : "BROKEN", wrong, skipped, still, canvas.top(), canvas.bottom(), Y + H, trace.c_str()); std::fflush(stdout); break; }
      prev = Y; if (r.status == TrackStatus::Placed && r.confidence < 0.95) for (int d = 0; d < lose; ++d) at += 26.6;
    }
  }
}
