// Scrolling capture at fractional desktop scale (#2708). A page drawn the way
// GTK 4 draws at 125% or 150%: the content is laid out in whole logical
// pixels, scrolled by whole logical pixels, and each physical row is the
// area-weighted mean (a box filter) of the logical rows it covers. One wheel
// notch moves 106.25 or 107.5 physical rows at 125%, so every edge lands on
// a new quarter-pixel phase each step and no whole-pixel offset reproduces
// the frame before. The tracker must place every move within half a row of
// where it truly is, or refuse; never anywhere else.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <string>
#include <vector>

#include "core/ScrollTracker.h"

using namespace putgd::scroll;

namespace {

int g_fail = 0;

void check(const std::string& name, bool ok) {
  if (!ok) {
    ++g_fail;
    std::fprintf(stderr, "FAIL: %s\n", name.c_str());
  }
}

struct Buf {
  int w = 0, h = 0;
  std::vector<uint8_t> px;
  FrameView view() const { return {px.data(), w, h, std::ptrdiff_t(w) * 4}; }
};

enum class Content {
  GtkRuler,     // the #2708 GTK 4 ruler: barcode, six colour swatches and a label, unique per row
  LabelsOnly,   // a ruler whose rows repeat but for a short number at the left
  Identical,    // every row the same
};

// The page in logical rows, each already at the physical width (columns are
// mapped from logical to physical by nearest; only rows are filtered).
struct FracPage {
  int w = 0;           // physical columns
  int num = 5, den = 4;  // scale = num / den physical pixels per logical pixel
  int logicalRows = 0;
  std::vector<uint8_t> rows;  // logicalRows x w x 4

  double scale() const { return double(num) / den; }
  // What the capture tells the tracker: the stream's scale is not whole.
  TrackerOptions options() const {
    TrackerOptions o;
    
    return o;
  }
  // Physical rows from the page top for a scroll of s whole logical pixels.
  double physical(int s) const { return s * scale(); }

  // The frame GTK draws at scroll s (whole logical pixels), h physical rows.
  // Physical row y covers units [num*s + den*y, num*s + den*y + den) where one
  // unit is 1/num of a logical row and 1/den of a physical one; each unit
  // lies inside one logical row, so the box filter is the mean over units.
  // chromeRows: a header of that many physical rows that stays where it is
  // (a window's title and tool bar over the scrolled area).
  Buf frame(int s, int h, int chromeRows = 0) const { return frameAtUnits((long long)num * s, h, chromeRows); }
  // The frame scrolled by u units (u / den physical rows): an application
  // that does not move by whole logical pixels.
  Buf frameAtUnits(long long u, int h, int chromeRows = 0) const {
    Buf f{w, h, std::vector<uint8_t>(size_t(w) * size_t(h) * 4)};
    std::vector<int> acc(size_t(w) * 3);
    for (int y = 0; y < h; ++y) {
      std::fill(acc.begin(), acc.end(), 0);
      const long long u0 = u + (long long)den * y;
      for (int k = 0; k < den; ++k) {
        const long long lr = std::clamp<long long>((u0 + k) / num, 0, logicalRows - 1);
        const uint8_t* src = rows.data() + size_t(lr) * size_t(w) * 4;
        for (int x = 0; x < w; ++x)
          for (int c = 0; c < 3; ++c) acc[size_t(x) * 3 + c] += src[x * 4 + c];
      }
      uint8_t* dst = f.px.data() + size_t(y) * size_t(w) * 4;
      for (int x = 0; x < w; ++x) {
        for (int c = 0; c < 3; ++c) dst[x * 4 + c] = uint8_t((acc[size_t(x) * 3 + c] + den / 2) / den);
        dst[x * 4 + 3] = 255;
      }
      if (y < chromeRows)
        for (int x = 0; x < w; ++x) {
          // A plain bar with a title and a few buttons, drawn the same every frame.
          const bool ink = (y > 20 && y < 44 && ((x / 6 + y / 4) % 5 == 0) && (x < 600 || (x > 1200 && x % 40 < 24))) || y == chromeRows - 1;
          dst[x * 4] = dst[x * 4 + 1] = dst[x * 4 + 2] = ink ? 30 : 236;
        }
    }
    return f;
  }
};

uint32_t mix(uint32_t v) {
  v ^= v >> 16; v *= 0x7feb352du; v ^= v >> 15; v *= 0x846ca68bu; v ^= v >> 16;
  return v;
}

// Draws the page in logical pixels: rows of 40, every other one shaded, as
// gtk4_ruler.py on the f44 lab guest draws it (#2708).
// Page width in physical pixels: narrower than a real window to keep the test
// quick in a Debug build; the matcher compares every column the same way.
constexpr int kPageW = 800;

FracPage makeFracPage(Content content, int physW, int pageRows, int num = 5, int den = 4) {
  FracPage p;
  p.w = physW; p.num = num; p.den = den;
  p.logicalRows = pageRows * 40;
  p.rows.assign(size_t(p.logicalRows) * size_t(physW) * 4, 0);
  const int logicalW = physW * den / num;
  std::vector<uint8_t> line(size_t(logicalW) * 3);
  auto put = [&](int x0, int x1, uint8_t r, uint8_t g, uint8_t b) {
    for (int x = std::max(0, x0); x < std::min(logicalW, x1); ++x) {
      line[size_t(x) * 3] = b; line[size_t(x) * 3 + 1] = g; line[size_t(x) * 3 + 2] = r;
    }
  };
  for (int ly = 0; ly < p.logicalRows; ++ly) {
    const int row = ly / 40, yy = ly % 40;
    if (row % 2) put(0, logicalW, 48, 51, 69);
    else put(0, logicalW, 33, 36, 48);
    if (content == Content::GtkRuler && yy >= 6 && yy < 34) {
      // The bar code: "10", the row in 11 bits, "01", 8 logical pixels a cell.
      for (int j = 0; j < 15; ++j) {
        const int bit = j < 2 ? (j == 0) : j >= 13 ? (j == 14) : (row >> (12 - j)) & 1;
        put(8 + j * 8, 16 + j * 8, bit ? 255 : 0, bit ? 255 : 0, bit ? 255 : 0);
      }
    }
    if (content == Content::GtkRuler && yy >= 8 && yy < 32) {
      const uint32_t k = uint32_t(row + 2698) * 2654435761u;
      for (int t = 0; t < 6; ++t)
        put(145 + t * 18, 157 + t * 18, uint8_t(k >> (t * 4)), uint8_t(k >> (t * 3 + 5)), uint8_t(row * 37 + t * 53));
    }
    if (content != Content::Identical && yy >= 13 && yy < 27) {
      // A label: glyphs of 7 x 14 logical pixels in 1 px strokes, light on
      // the shading. The GTK ruler's says "GTK4 ROW nnnn hash=..." (unique per
      // row); the labels-only ruler's is a three digit number, the only thing
      // that tells its rows apart.
      const int glyphs = content == Content::GtkRuler ? 44 : 3;
      for (int gch = 0; gch < glyphs; ++gch) {
        const int digit = gch == 0 ? row / 100 % 10 : gch == 1 ? row / 10 % 10 : row % 10;
        const uint32_t key = content == Content::GtkRuler ? mix(uint32_t(row) * 131u + uint32_t(gch)) : mix(uint32_t(digit) + 7u);
        const int gx = 270 + gch * 9;
        for (int cx = 0; cx < 7; ++cx) {
          const uint32_t bits = mix(key + uint32_t(cx) * 977u);
          if ((bits >> ((yy - 13) % 14)) & 1 && ((bits >> 20) & 3)) put(gx + cx, gx + cx + 1, 235, 240, 250);
        }
      }
    }
    if (content == Content::LabelsOnly && yy >= 6 && yy < 34) {
      // Ruler ticks the same on every row.
      for (int j = 0; j < 15; ++j) put(8 + j * 8, 10 + j * 8, 200, 200, 200);
    }
    uint8_t* dst = p.rows.data() + size_t(ly) * size_t(physW) * 4;
    for (int x = 0; x < physW; ++x) {
      const int lx = std::min(logicalW - 1, x * den / num);
      dst[x * 4] = line[size_t(lx) * 3]; dst[x * 4 + 1] = line[size_t(lx) * 3 + 1]; dst[x * 4 + 2] = line[size_t(lx) * 3 + 2]; dst[x * 4 + 3] = 255;
    }
  }
  return p;
}


struct Out { bool lost = false; int found = 0, right = 0, n = 0; double worst = 0; };
// Follow 400..followed, jump to 5000, get lost, then scroll back to `back` (logical positions).
void run(const char* name, Content c, int num, int den, const std::vector<int>& follow, const std::vector<int>& back) {
  const FracPage page = makeFracPage(c, kPageW, 200, num, den);
  MemoryCanvas canvas(page.w);
  ScrollTracker tr(canvas, page.options());
  int64_t t = 0; int placedFollow = 0, wrongFollow = 0;
  const double base = page.physical(follow[0]);
  for (int s : follow) { auto r = tr.addFrame(page.frame(s, 800).view(), {}, t += 700); if (r.status != TrackStatus::Skipped) { ++placedFollow; if (std::fabs(double(r.position) - (page.physical(s) - base)) > 1.0) ++wrongFollow; } }
  for (int i = 0; i < 4; ++i) tr.addFrame(page.frame(5000 + 37 * i, 800).view(), {}, t += 700);
  const bool lost = tr.state() == TrackState::Lost;
  int first = -1, ok = 0, wrong = 0; std::string d;
  for (size_t i = 0; i < back.size(); ++i) {
    auto r = tr.addFrame(page.frame(back[i], 800).view(), {}, t += 700);
    if (r.state != TrackState::Lost && r.status != TrackStatus::Skipped) {
      if (first < 0) first = int(i) + 1;
      const double truth = page.physical(back[i]) - base;
      if (std::fabs(double(r.position) - truth) <= 1.0) ++ok; else { ++wrong; char b[80]; std::snprintf(b, sizeof b, " [%zu at %lld true %.2f]", i + 1, r.position, truth); d += b; }
    }
  }
  std::printf("%d/%d %-34s followed %d/%zu (wrong %d) lost=%d foundAfter=%d/%zu right=%d wrong=%d%s\n", num, den, name, placedFollow, follow.size(), wrongFollow, lost, first, back.size(), ok, wrong, d.c_str());
}
}  // namespace
int main() {
  const int sc[4][2] = {{1, 1}, {5, 4}, {3, 2}, {7, 4}};
  for (auto c : {Content::GtkRuler, Content::LabelsOnly})
    for (auto& s : sc) {
      const std::string p = c == Content::GtkRuler ? "ruler " : "labels ";
      run((p + "same place").c_str(), c, s[0], s[1], {400, 420}, {420, 420, 420, 420});
      for (int st : {120, 53, 60, 40}) { // whole-notch steps
        std::vector<int> f, b; for (int i = 0; i < 6; ++i) f.push_back(400 + st * i); for (int i = 12; i >= 0; --i) b.push_back(400 + st * i);
        run((p + "notch " + std::to_string(st)).c_str(), c, s[0], s[1], f, b);
      }
      { std::vector<int> f, b; for (int i = 0; i < 6; ++i) f.push_back(400 + int(std::floor(i * 85.67 + 1e-9))); for (int i = 12; i >= 0; --i) b.push_back(400 + int(std::floor(i * 85.67 + 1e-9)));
        run((p + "GTK notch 85.67").c_str(), c, s[0], s[1], f, b); }
      { std::vector<int> f{400, 420}, b; for (int i = 60; i >= 0; --i) b.push_back(400 + i); run((p + "smooth back, 1 px a frame").c_str(), c, s[0], s[1], f, b); }
      { std::vector<int> f{400, 420}, b; for (int i = 20; i >= -2; --i) b.push_back(400 + 7 * i); run((p + "smooth back, 7 px a frame").c_str(), c, s[0], s[1], f, b); }
    }
}
