// live PAGE.raw live-steps.txt FIRST LAST : each live capture up to the frame in which the header sticks, then that frame at every place it can have been, then three more steps
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>
#include "core/ScrollTracker.h"
using namespace putgd::scroll;
struct Cap { std::string name, who; long long t; int next; std::vector<std::pair<long long, int>> f; };
int main(int, char** argv) {
  std::ifstream s(argv[1], std::ios::binary); int w, ph; s >> w >> ph; s.get(); std::vector<uint8_t> px(size_t(w) * ph * 4); s.read((char*)px.data(), px.size());
  std::vector<Cap> caps; std::ifstream in(argv[2]); std::string l;
  while (std::getline(in, l)) { std::istringstream i(l); if (l[0] == '#') { Cap c; std::string h; i >> h >> c.name >> c.who >> c.t >> c.next; caps.push_back(c); continue; } long long t; int y; i >> t >> y; caps.back().f.push_back({t, y}); }
  const int H = 860, S = 90, L = 338, R = 1160, head = 38; std::vector<uint8_t> f(size_t(w) * H * 4);
  for (int c = std::atoi(argv[3]); c < std::min<int>(std::atoi(argv[4]), caps.size()); ++c) {
    const Cap& cap = caps[c]; const int from = cap.f.back().second;
    for (int Y1 = cap.next ? cap.next : 92; Y1 <= (cap.next ? cap.next : from + 90); ++Y1) {
      MemoryCanvas canvas(w); TrackerOptions o; o.maxOutputRows = 60000; ScrollTracker t(canvas, o);
      auto seq = cap.f; seq.push_back({cap.t, Y1}); for (int k = 1; k < 4; ++k) seq.push_back({cap.t + 27 * k, Y1 + 20 * k});
      std::printf("%s %s from %d to %d:", cap.name.c_str(), cap.who.c_str(), from, Y1);
      for (size_t n = 0; n < seq.size(); ++n) {
        const int Y = seq[n].second;
        for (int r = 0; r < H; ++r) {
          uint8_t* d = &f[size_t(r) * w * 4]; std::memcpy(d, &px[size_t(Y + r) * w * 4], size_t(w) * 4);
          if (Y > S) { const uint8_t* fx = &px[size_t(S + r) * w * 4]; if (r < head) std::memcpy(d, fx, size_t(w) * 4); else { std::memcpy(d, fx, size_t(L) * 4); std::memcpy(d + R * 4, fx + R * 4, size_t(w - R) * 4); } }
        }
        const TrackResult r = t.addFrame(FrameView{f.data(), w, H, std::ptrdiff_t(w) * 4}, {}, seq[n].first);
        if (n + 5 >= seq.size()) std::printf(" | %d %s %d %lld %.4f", Y, toString(r.status), r.offset, r.position, r.confidence);
      }
      std::printf("\n"); std::fflush(stdout);
    }
  }
}
