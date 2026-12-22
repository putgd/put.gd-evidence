// top PAGE.raw : #2829's capture on the way to the top, frame by frame; then the same first frame followed by jumps of every size
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <vector>
#include "core/ScrollTracker.h"
using namespace putgd::scroll;
int main(int argc, char** argv) {
  std::ifstream s(argv[1], std::ios::binary); int w, ph; s >> w >> ph; s.get(); std::vector<uint8_t> px(size_t(w) * ph * 4); s.read((char*)px.data(), px.size());
  const int H = 720; auto at = [&](int y) { return FrameView{px.data() + size_t(y) * w * 4, w, H, std::ptrdiff_t(w) * 4}; };
  for (int y : {21070, 13030, 12790}) {
    unsigned long long sum = 0; const uint8_t* f = px.data() + size_t(y) * w * 4;
    for (int r = 0; r < H; r += 16) for (int x = 0; x < w * 4; x += 4) { const uint8_t* p = f + size_t(r) * w * 4 + x; sum = sum * 31 + p[0] + (p[1] << 8) + (p[2] << 16); }
    std::printf("page at %d: checksum %llu\n", y, sum % 100000);
  }
  TrackerOptions o; o.maxOutputRows = 30000; MemoryCanvas c(w); ScrollTracker t(c, o);
  const long long q[] = {236367, 236404, 236436, 236439, 236460, 240285}; const int y[] = {21070, 13030, 12790, 12790, 12790, 12790};
  for (int i = 0; i < 6; ++i) { const TrackResult r = t.addFrame(at(y[i]), {}, q[i]); std::printf("t=%lld page moved %d: %s offset %d position %lld added %d/%d confidence %.2f reason %d state %d\n", q[i], y[i] - 21070, toString(r.status), r.offset, r.position, r.addedTop, r.addedBottom, r.confidence, int(r.reason), int(t.state())); }
  t.finish(); if (argc > 2) { const auto im = c.image(c.top(), c.bottom()); std::ofstream(argv[2], std::ios::binary).write((const char*)im.data(), std::streamsize(im.size())); }
  std::printf("picture: rows %lld to %lld, %lld px\n", 21070 + c.top(), 21070 + c.bottom(), c.bottom() - c.top());
  int n = 0, wrong = 0, first = 0;
  for (int a : {21070, 14003, 15017}) for (int b = 5; b < a - H; b += 53) { if (b + H > 16000 && b < 20000) continue; MemoryCanvas d(w); ScrollTracker u(d, o); u.addFrame(at(a), {}, 0); const TrackResult r = u.addFrame(at(b), {}, 37); ++n; if (r.status == TrackStatus::Placed) { ++wrong; if (first++ < 6) std::printf("  wrong: from %d up %d, joined at %d, confidence %.2f\n", a, b - a, r.offset, r.confidence); } }
  std::printf("jumps up past the screen: %d, joined wrongly %d\n", n, wrong);
}
