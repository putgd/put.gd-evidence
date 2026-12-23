// card PAGE.raw STEP H CX CY CW CH : #2828 without a desktop. The page is turned down six steps, up two, then to the end,
// one frame per step (FR frames per step), with an old warning card over the region: never | for the first frame only | for the first N frames | all the time
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <vector>
#include "core/ScrollTracker.h"
using namespace putgd::scroll;
int main(int argc, char** v) {
  std::ifstream s(v[1], std::ios::binary); int w, ph; s >> w >> ph; s.get(); std::vector<uint8_t> px(size_t(w) * ph * 4); s.read((char*)px.data(), px.size());
  const int step = atoi(v[2]), H = atoi(v[3]), cx = atoi(v[4]), cy = atoi(v[5]), cw = atoi(v[6]), ch = atoi(v[7]);
  std::vector<int> at{0}; auto go = [&](int d) { int y = std::max(0, std::min(ph - H, at.back() + d)); at.push_back(y); }; for (int i = 0; i < 6; ++i) go(step); go(-step); go(-step); while (at.back() < ph - H) go(step);
  for (int cover : {0, 1, 3, 8, 100000}) for (int fr : {1, 3}) {
    MemoryCanvas c(w); ScrollTracker t(c); int n = 0, placed = 0, still = 0, skipped = 0, wrongAt = 0; std::vector<uint8_t> f(size_t(w) * H * 4);
    for (int y : at) for (int k = 0; k < fr; ++k) {
      std::memcpy(f.data(), &px[size_t(y) * w * 4], f.size());
      if (n < cover) for (int r = cy; r < std::min(H, cy + ch); ++r) for (int x = cx; x < std::min(w, cx + cw); ++x) { uint8_t* p = &f[(size_t(r) * w + x) * 4]; const bool ink = ((r - cy) / 9) % 3 == 1 && ((x - cx) * 7 / 5) % 11 < 6; p[0] = p[1] = p[2] = ink ? 40 : 245; p[3] = 255; }
      const auto r = t.addFrame(FrameView{f.data(), w, H, std::ptrdiff_t(w) * 4}); ++n;
      if (r.status == TrackStatus::Placed) ++placed; else if (r.status == TrackStatus::NoMovement) ++still; else ++skipped; if (r.position != y) ++wrongAt;
    }
    std::printf("card on the first %d frames, %d frames a step: height %d of %d, frames %d placed %d still %d not placed %d, at a wrong place %d\n", cover, fr, int(c.bottom() - c.top()), ph, n, placed, still, skipped, wrongAt);
  }
}
