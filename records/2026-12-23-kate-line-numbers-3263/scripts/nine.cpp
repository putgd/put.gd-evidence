// nine TRUTH FRAME.png.. : the first frames of a capture whose first step is read as 9 px; every choice of which of frames 5..9 to leave out
#include "ScrollTracker.h"
#include <QImage>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <vector>
using namespace putgd::scroll;
int main(int argc, char** argv) {
  std::ifstream in(argv[1]); std::vector<long long> at, pos; for (long long t, p; in >> t >> p;) at.push_back(t), pos.push_back(p);
  std::vector<QImage> im; for (int i = 2; i < argc && im.size() < at.size() && im.size() < 16; ++i) im.push_back(QImage(argv[i]).convertToFormat(QImage::Format_RGB32));
  const int n = int(im.size()), W = im[0].width(), H = im[0].height();
  for (int m = 0; m < 32; ++m) {
    MemoryCanvas c(W); ScrollTracker t(c, TrackerOptions{}); std::printf("%2d:", m); bool bad = false;
    for (int i = 0; i < n; ++i) {
      if (i >= 5 && i < 10 && (m >> (i - 5) & 1)) continue;
      const auto r = t.addFrame({im[i].constBits(), W, H, im[i].bytesPerLine()}, {}, at[i]);
      if (r.status == TrackStatus::Skipped) std::printf(" -"); else { std::printf(" %lld", (long long)r.position); if (std::llabs(r.position - pos[i]) > 3) std::printf("!%lld(%.2f)", pos[i], r.confidence), bad = true; }
    }
    std::printf("%s\n", bad ? "  WRONG" : "");
  }
}
