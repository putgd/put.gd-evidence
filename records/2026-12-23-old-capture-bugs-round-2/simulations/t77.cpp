// tab PAGE.raw : two frames of the ruler page of #3036, the second one step further; every 7 px (#3077) and every 20 px (#3079)
#include <cstdio>
#include <fstream>
#include <vector>
#include "core/ScrollTracker.h"
using namespace putgd::scroll;
int main(int, char** argv) {
  std::ifstream s(argv[1], std::ios::binary); int w, ph; s >> w >> ph; s.get(); std::vector<uint8_t> px(size_t(w) * ph * 4); s.read((char*)px.data(), px.size());
  const int H = 800; const auto at = [&](int y) { return FrameView{px.data() + size_t(y) * w * 4, w, H, std::ptrdiff_t(w) * 4}; };
  const auto table = [&](int every, std::vector<int> steps) {
    for (int step : steps) for (int kind = 0; kind < 1; ++kind) {
      const double part[] = {1.0, 0.73, 1.3, 0.0}; int n = 0, right = 0, still = 0, skipped = 0, wrong = 0;
      for (int y = 240; y + step + H <= ph; y += every) {
        MemoryCanvas c(w); ScrollTracker t(c); t.addFrame(at(y)); const int est = int(step * part[kind]);
        const auto r = t.addFrame(at(y + step), kind == 3 ? TrackerHint{} : TrackerHint{true, est, est * 35 / 100 + 12});
        ++n; if (r.position == step && r.status == TrackStatus::Placed) ++right; else if (r.status == TrackStatus::NoMovement) ++still; else if (r.status == TrackStatus::Placed) { ++wrong; std::printf("  wrong: from row %d, step %d, placed %d\n", y, step, int(r.position)); } else ++skipped;
      }
      std::printf("every %d step %d %s: places %d right %d still %d refused %d wrong %d\n", every, step, kind == 3 ? "by hand" : kind == 0 ? "estimate fits" : kind == 1 ? "estimate 0.73" : "estimate 1.3", n, right, still, skipped, wrong);
    }
  };
  if (argv[2][0] == '7') table(7, {200, 280, 300, 360}); else table(20, {160, 320, 400});
}
