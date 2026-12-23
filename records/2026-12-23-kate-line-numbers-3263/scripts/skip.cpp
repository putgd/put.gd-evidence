// skip NAME TRUTH FRAME.png.. : one recorded capture of a list, its first frames played many times with different ones left out.
// TRUTH has a line "time position" per frame. Every placed frame is compared with its true position.
#include "ScrollTracker.h"
#include <QImage>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <random>
#include <vector>
using namespace putgd::scroll;
int main(int argc, char** argv) {
  std::ifstream in(argv[2]);
  std::vector<long long> at, pos;
  for (long long t, p; in >> t >> p;) at.push_back(t), pos.push_back(p);
  std::vector<QImage> im;
  for (int i = 3; i < argc && im.size() < at.size(); ++i) im.push_back(QImage(argv[i]).convertToFormat(QImage::Format_RGB32));
  const int n = int(im.size()), W = im[0].width(), H = im[0].height();
  std::vector<std::vector<bool>> plans;
  for (int k = 1; k <= 4; ++k)
    for (int p = 0; p < k; ++p) {
      std::vector<bool> keep(n);
      for (int i = 0; i < n; ++i) keep[i] = i == 0 || i % k == p;
      plans.push_back(keep);
    }
  std::mt19937 rng(7);
  for (int r = 0; r < 8; ++r) {
    std::vector<bool> keep(n);
    for (int i = 0; i < n; ++i) keep[i] = i == 0 || rng() % 100 < 45;
    plans.push_back(keep);
  }
  int placed = 0, wrong = 0, lost = 0, frames = 0, plansWrong = 0;
  for (size_t q = 0; q < plans.size(); ++q) {
    MemoryCanvas canvas(W);
    ScrollTracker tracker(canvas, TrackerOptions{});
    bool bad = false;
    long long before = 0;
    for (int i = 0; i < n; ++i) {
      if (!plans[q][i]) continue;
      const auto r = tracker.addFrame({im[i].constBits(), W, H, im[i].bytesPerLine()}, {}, at[i]);
      ++frames;
      if (r.status == TrackStatus::Skipped) { ++lost; continue; }
      ++placed;
      if (std::llabs(r.position - pos[i]) > 3) {
        ++wrong;
        if (!bad) std::printf("WRONG %s plan %zu frame %d from %lld true %lld placed %lld off %d conf %.2f\n", argv[1], q, i, before, pos[i], (long long)r.position, r.offset, r.confidence);
        bad = true;
      }
      before = pos[i];
    }
    plansWrong += bad;
  }
  std::printf("SUM %s frames %d placed %d wrong %d lost %d plans %zu with a wrong step %d\n", argv[1], frames, placed, wrong, lost, plans.size(), plansWrong);
}
