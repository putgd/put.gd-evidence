// r3036 page.raw frames.txt [WARN] : each logged frame at the place its checksum gives, with the logged hint
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <map>
#include <string>
#include <vector>
#include "core/ScrollTracker.h"
using namespace putgd::scroll;
int main(int, char** v) {
  std::ifstream s(v[1], std::ios::binary); int w, ph; s >> w >> ph; s.get(); std::vector<uint8_t> px(size_t(w) * ph * 4); s.read((char*)px.data(), px.size()); const int H = 800;
  std::map<unsigned, std::vector<int>> at;
  for (int p = 0; p + H <= ph; ++p) { unsigned long long sum = 0; for (int y = 0; y < H; y += 16) { const uint8_t* l = &px[size_t(p + y) * w * 4]; for (int x = 0; x < w * 4; x += 4) sum = sum * 31 + l[x] + (l[x + 1] << 8) + (l[x + 2] << 16); } at[sum % 100000].push_back(p); }
  MemoryCanvas canvas(w); TrackerOptions o; o.maxOutputRows = 30000; ScrollTracker t(canvas, o); std::ifstream f(v[2]); long long ms; unsigned sum; int hint, unc, off, pos, last = 0; std::string st; int wrong = 0, n = 0, missing = 0;
  while (f >> ms >> sum >> hint >> unc >> st >> off >> pos) {
    int y = -1, many = 0; for (int p : at[sum]) { ++many; if (p >= last && (y < 0 || p < y)) y = p; } ++n;
    if (y < 0) { ++missing; std::printf("t %lld: no place for its checksum (log: %s %d at %d)\n", ms, st.c_str(), off, pos); continue; }
    TrackerHint h; if (unc >= 0) { h.known = true; h.offset = hint; h.uncertainty = unc; }
    const TrackResult r = t.addFrame(FrameView{&px[size_t(y) * w * 4], w, H, std::ptrdiff_t(w) * 4}, h, ms);
    const bool bad = r.status != TrackStatus::Skipped && r.position != y;
    if (bad || y != pos || r.status == TrackStatus::Skipped || (y != last && st != "placed")) std::printf("t %lld page %d (+%d) hint %d+-%d | log: %s %d at %d | here: %s %d at %lld conf %.2f%s\n", ms, y, y - last, hint, unc, st.c_str(), off, pos, toString(r.status), r.offset, r.position, r.confidence, bad ? " WRONG" : "");
    wrong += bad; last = y;
  }
  const auto tot = t.finish();
#ifdef WARN
  std::printf("frames that do not match the picture: %d\n", tot.mismatched);
#endif
  std::printf("== %d frames, %d without a place, %d placed wrong; picture %lld rows of %d\n", n, missing, wrong, (long long)canvas.bottom(), last + H);
}
