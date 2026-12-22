#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <string>
#include <vector>
#include "core/ScrollTracker.h"
using namespace putgd::scroll;
struct Buf {
  int w = 0, h = 0;
  std::vector<uint8_t> px;
  FrameView view() const { return {px.data(), w, h, std::ptrdiff_t(w) * 4}; }
};

Buf cropFrame(const Buf& page, int y0, int h, int stickyH = 0) {
  Buf f{page.w, h, std::vector<uint8_t>(size_t(page.w) * size_t(h) * 4)};
  for (int y = 0; y < h; ++y) {
    const int srcY = y < stickyH ? y : y0 + y;
    std::memcpy(f.px.data() + size_t(y) * size_t(page.w) * 4,
                page.px.data() + size_t(srcY) * size_t(page.w) * 4,
                size_t(page.w) * 4);
  }
  return f;
}
struct RowLayout {
  int labelX, letter, letterRow, letterRows, dotRows;  // where the label starts, and its letters' size
  int barX, barPitch, barWidth, bars, barGap;          // barGap: plain rows above and below a bar
  int cellX, cells;
};
// The lab's page (tools/lab/surface_driver/fixtures/scroll_ruler.py). Its
// labels' words come back every four rows, so any two parts of the page have
// much in common a whole number of rows apart.
constexpr RowLayout kLabRows{16, 8, 13, 14, 1, 208, 24, 24, 13, 0, 528, 1000};
// The page of #2827: every label but its number is the same.
constexpr RowLayout kSameWordRows{20, 8, 12, 16, 1, 360, 56, 52, 10, 3, 965, 19};

Buf makeNumberedRows(const RowLayout& l, int w, int rows) {
  constexpr int rowH = 40;
  static const char* const words[] = {"saved picture", "numbered line", "plain sample", "test content"};
  Buf page{w, rows * rowH, std::vector<uint8_t>(size_t(w) * size_t(rows * rowH) * 4, 255)};
  for (int n = 0; n < rows; ++n) {
    const bool lab = l.cellX == 528;
    char label[40];
    std::snprintf(label, sizeof label, lab ? "Row %04d %s" : "Synthetic row %03d", n, words[n % 4]);
    const int code = lab ? (n + 1) ^ ((n + 1) >> 1) : n, letters = int(std::strlen(label));
    for (int y = 0; y < rowH; ++y) {
      uint8_t* row = page.px.data() + size_t(n * rowH + y) * size_t(w) * 4;
      for (int x = 0; x < w; ++x) {
        int r = n % 2 ? 0xeb : 0xc2, g = 0xd4, b = 0xf7;
        const int bar = (x - l.barX) / l.barPitch, cell = (x - l.cellX) / 16;
        const int letter = (x - l.labelX) / l.letter, lx = (x - l.labelX) % l.letter, ly = y - l.letterRow;
        if (x >= l.cellX && cell < l.cells) {
          const double v = ((n * 571 + cell * 941 + n * cell * 47) % 997) / 997.0;
          r = int(std::lround(v * 255));
          g = int(std::lround((1 - v) * 255));
          b = 79;
        } else if (x >= l.barX && bar < l.bars && (x - l.barX) % l.barPitch < l.barWidth) {
          if (y >= l.barGap && y < rowH - l.barGap) r = g = b = (code >> bar) & 1 ? 0 : 255;
        } else if (x >= l.labelX && letter < letters && label[letter] != ' ' && lx < l.letter - 2 && ly >= 0 &&
                   ly < l.letterRows) {
          // A made-up letter, the same wherever it stands: lines of three dots.
          uint32_t dots = (uint32_t(uint8_t(label[letter])) * uint32_t(l.letterRows) + uint32_t(ly / l.dotRows)) * 2654435761u;
          dots = (dots ^ (dots >> 15)) * 2246822519u;
          if ((dots >> (20 + lx / (l.letter / 3))) & 1u) r = g = b = 24;
        }
        row[4 * x + 0] = uint8_t(b);
        row[4 * x + 1] = uint8_t(g);
        row[4 * x + 2] = uint8_t(r);
      }
    }
  }
  return page;
}


int main(int argc, char** argv) {
  // LETTER ROWS [PAGE.ppm]: a page of 100 rows, its letters LETTER wide and ROWS high. Two frames of 1000x720 per
  // jump: one at A, one at B. Prints every jump joined at a wrong place, then the counts. PAGE.ppm saves the page.
  RowLayout l = kLabRows; l.labelX = 12; l.letter = std::atoi(argv[1]); l.letterRows = std::atoi(argv[2]); l.dotRows = 1; l.letterRow = (40 - l.letterRows) / 2;
  const Buf page = makeNumberedRows(l, 1000, 100); int n[2][3] = {};
  if (argc > 3) { FILE* f = std::fopen(argv[3], "wb"); std::fprintf(f, "P6 %d %d 255\n", page.w, page.h); for (size_t i = 0; i < page.px.size(); i += 4) { std::fputc(page.px[i + 2], f); std::fputc(page.px[i + 1], f); std::fputc(page.px[i], f); } std::fclose(f); }
  for (int a = 0; a <= 3280; a += 205) for (int b = 31; b <= 3280; b += 173) {
    MemoryCanvas c(1000); ScrollTracker t(c); t.addFrame(cropFrame(page, a, 720).view(), {}, 0);
    const TrackResult r = t.addFrame(cropFrame(page, b, 720).view(), {}, 30); const bool p = r.status == TrackStatus::Placed;
    if (p && r.offset != b - a) std::printf("from %d to %d: moved %d, joined at %d, confidence %.2f\n", a, b, b - a, r.offset, r.confidence);
    ++n[std::abs(a - b) > 672][!p ? 2 : r.offset == b - a ? 0 : 1];
  }
  std::printf("letter %s rows %s: overlapping right %d wrong %d skipped %d; past the screen wrong %d skipped %d\n", argv[1], argv[2], n[0][0], n[0][1], n[0][2], n[1][1], n[1][2]);
}
