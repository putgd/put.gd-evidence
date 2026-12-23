// pane SHOT PAGE POSITIONS OUT : the browser pane of #2706 (header and footer stay, the page between them moves) at the logged positions; counts the header's colour in the page
#include "core/ScrollTracker.h"
#include <QImage>
#include <QPainter>
#include <cstdio>
#include <fstream>
#include <map>
using namespace putgd::scroll;
int main(int, char** v) {
  const int X = 120, Y = 113, W = 1620, H = 893, sx = 225, sy = 56, cw = 1210, ch = 775;
  const QImage base = QImage(v[1]).convertToFormat(QImage::Format_RGB32).copy(X, Y, W, H), page = QImage(v[2]).convertToFormat(QImage::Format_RGB32); std::ifstream in(v[3]);
  MemoryCanvas c(W); ScrollTracker t(c); long long at = 0, pos; int bad = 0, n = 0; QImage im;
  while (in >> pos) { im = base.copy(); { QPainter p(&im); p.drawImage(QPoint(sx, sy), page, QRect(0, int(pos), cw, ch)); } const auto r = t.addFrame({im.constBits(), W, H, im.bytesPerLine()}, {}, at += 33); bad += r.position != pos; ++n; }
  const FrameView last{im.constBits(), W, H, im.bytesPerLine()}; const auto e = t.finish(&last); const auto px = c.image(e.top, e.bottom); const QImage out(px.data(), W, int(e.bottom - e.top), W * 4, QImage::Format_RGB32); out.save(v[4]);
  int wrong = 0; std::map<int, int> rows; for (int y = 0; y < page.height() && y + sy < out.height(); ++y) for (int x = 0; x < cw; ++x) { const QRgb a = out.pixel(x + sx, y + sy), b = page.pixel(x, y); if (std::abs(qRed(a) - qRed(b)) > 24 || std::abs(qGreen(a) - qGreen(b)) > 24 || std::abs(qBlue(a) - qBlue(b)) > 24) { ++wrong; ++rows[y]; } }
  printf("frames %d wrong steps %d height %d wrong %d:", n, bad, out.height(), wrong); int k = 0; for (auto& [y, q] : rows) if (++k < 25) printf(" %d(%d)", y, q); printf("\n");
}
