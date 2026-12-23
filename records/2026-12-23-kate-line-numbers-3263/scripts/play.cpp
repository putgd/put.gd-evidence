// play LIST OUT.png [x,y,w,h excluded] [hint]: frames (one path per line, optional TAB time) through one tracker.
// DUMP=c0,c1,r0,r1 prints the masks of those cells after every moving frame.
#define private public
#include "core/ScrollTracker.h"
#undef private
#include <QImage>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <memory>
#include <string>
using namespace putgd::scroll;
int main(int n, char** v) {
  std::ifstream in(v[1]); std::string line; std::unique_ptr<MemoryCanvas> c; std::unique_ptr<ScrollTracker> t; int i = 0, W = 0, D[4] = {-1}; double ms = 0;
  if (const char* e = getenv("DUMP")) sscanf(e, "%d,%d,%d,%d", D, D + 1, D + 2, D + 3);
  const bool quiet = getenv("QUIET"); QImage im;
  while (std::getline(in, line)) {
    long long at = i * 100LL; if (auto k = line.find('\t'); k != std::string::npos) { at = atoll(line.c_str() + k + 1); line.resize(k); }
    im = QImage(QString::fromStdString(line)).convertToFormat(QImage::Format_RGB32); if (im.isNull()) { printf("no %s\n", line.c_str()); return 1; }
    if (!t) { W = im.width(); c = std::make_unique<MemoryCanvas>(W); t = std::make_unique<ScrollTracker>(*c); int r[4]; if (n > 3 && sscanf(v[3], "%d,%d,%d,%d", r, r + 1, r + 2, r + 3) == 4) t->setExcluded({r[0], r[1], r[2], r[3]}); }
    const auto b = std::chrono::steady_clock::now(); const auto r = t->addFrame({im.constBits(), im.width(), im.height(), im.bytesPerLine()}, {}, at); ms += std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - b).count();
    if (!quiet) printf("%d %s offset %d position %lld\n", i, toString(r.status), r.offset, r.position);
    if (D[0] >= 0 && r.offset) for (int y = D[2]; y < D[3]; ++y) { printf("  r%03d ", y); for (int x = D[0]; x < D[1]; ++x) { const size_t k = size_t(y) * t->cells_ + x; printf("%c", t->pinned_[k] ? 'P' : t->closed_[k] ? 'C' : t->stillNow_[k] ? 's' : t->blocked_[k] ? 'b' : t->pageMoved_[k] ? 'm' : '.'); } printf("\n"); }
    ++i;
  }
  const auto e = t->finish(); const int h = int(e.bottom - e.top); const auto px = c->image(e.top, e.bottom);
  QImage(px.data(), W, h, W * 4, QImage::Format_RGB32).save(v[2]);
  uint64_t q = 1469598103934665603ull; for (const uint8_t b : px) q = (q ^ b) * 1099511628211ull;
  printf("END %dx%d mismatched %d order %d ms/frame %.2f hash %016llx\n", W, h, e.mismatched, e.orderUnsure, ms / i, (unsigned long long)q);
}
