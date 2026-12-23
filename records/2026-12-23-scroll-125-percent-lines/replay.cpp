// Plays a folder of recorded frames through put.gd's scroll tracker, no desktop involved.
//   replay FRAMES_DIR TIMES.txt [OUT.png]
// TIMES.txt has a line for each frame: file name, a tab, milliseconds. Prints where every frame was put and saves the joined picture.
// Build it from a checkout of the repository:
//   g++ -std=c++20 -O2 -fPIC -Isrc replay.cpp src/core/ScrollTracker.cpp -o replay $(pkg-config --cflags --libs Qt6Gui)
#include "core/ScrollTracker.h"
#include <QImage>
#include <QString>
#include <cstdio>
#include <fstream>
#include <string>
using namespace putgd::scroll;
int main(int n, char** v) {
  if (n < 3) { std::puts("replay FRAMES_DIR TIMES.txt [OUT.png]"); return 2; }
  std::ifstream in(v[2]);
  std::string line;
  MemoryCanvas* canvas = nullptr;
  ScrollTracker* tracker = nullptr;
  long long before = 0;
  int width = 0;
  while (std::getline(in, line)) {
    const size_t tab = line.find('\t');
    const std::string name = line.substr(0, tab);
    const QImage im = QImage(QString::fromStdString(std::string(v[1]) + "/" + name)).convertToFormat(QImage::Format_RGB32);
    if (im.isNull()) { std::printf("can't read %s\n", name.c_str()); return 1; }
    if (!tracker) { width = im.width(); canvas = new MemoryCanvas(width); tracker = new ScrollTracker(*canvas); }
    const auto r = tracker->addFrame({im.constBits(), im.width(), im.height(), im.bytesPerLine()}, {}, tab == std::string::npos ? -1 : std::stoll(line.substr(tab + 1)));
    std::printf("%s %-10s at %6lld  moved %+5lld\n", name.c_str(), toString(r.status), (long long)r.position, (long long)r.position - before);
    before = r.position;
  }
  if (!tracker) return 1;
  const TrackTotals t = tracker->finish();
  std::printf("rows %lld, placed %d, skipped %d, mismatched %d, lost %d\n", t.bottom - t.top, t.placed, t.skipped, t.mismatched, int(tracker->state() == TrackState::Lost));
  if (n > 3) {
    QImage out(width, int(t.bottom - t.top), QImage::Format_RGB32);
    for (long long p = t.top; p < t.bottom; ++p) canvas->readRow(p, out.scanLine(int(p - t.top)));
    out.save(QString::fromLocal8Bit(v[3]));
  }
}
