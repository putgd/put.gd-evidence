// t4k : milliseconds per 3840 by 2160 frame, nightly and the change one after the other on each frame, with and without a video, short and long steps
#include "nn/src/core/ScrollTracker.h"
#define putgd putgd_b
#include "pr/src/core/ScrollTracker.h"
#undef putgd
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <iterator>
#include <string>
#include <vector>
namespace A = putgd::scroll; namespace N = putgd_b::scroll; constexpr int W = 3840, H = 2160, Z = 4;
static std::vector<uint8_t> slurp(const std::string& p) { std::ifstream f(p, std::ios::binary); return {std::istreambuf_iterator<char>(f), {}}; }
int main() {
  const auto page = slurp("rig/page.raw"), film = slurp("rig/films/cuts.raw"); const auto T = [] { return std::chrono::steady_clock::now(); };
  for (int video = 0; video < 2; ++video) for (int step : {12, 60, 300, 900, 1500}) {
    std::vector<uint32_t> px(size_t(W) * H); A::MemoryCanvas ca(W); N::MemoryCanvas cn(W); A::ScrollTracker a(ca); N::ScrollTracker n(cn); std::vector<double> ma, mn; int pos = 0, way = 1, wa = 0, wn = 0, start = 0;
    for (int i = 0; i < 24; ++i) {
      if (i) { if (pos + way * step > 5280 - H || pos + way * step < 0) way = -way; pos += way * step; }
      for (int y = 0; y < H; ++y) { const uint32_t* s = reinterpret_cast<const uint32_t*>(&page[size_t((pos + y) / Z) * 4000]); for (int x = 0; x < W; ++x) px[size_t(y) * W + x] = s[x / Z]; }
      if (video) for (int y = 0; y < 960; ++y) { const int at = 1800 + y - pos; if (at < 0 || at >= H) continue; const uint32_t* s = reinterpret_cast<const uint32_t*>(&film[8 + (size_t(i * 3 % 60) * 240 + y / Z) * 432 * 4]); for (int x = 0; x < 1728; ++x) px[size_t(at) * W + 2000 + x] = s[x / Z]; }
      const auto* b = reinterpret_cast<const uint8_t*>(px.data()); A::TrackerHint ha{i > 0, way * step, step / 3 + 4}; N::TrackerHint hn{i > 0, way * step, step / 3 + 4}; ha.driven = hn.driven = true; if (!i) { ha = {}; hn = {}; }
      double da = 0, dn = 0; for (int o = 0; o < 2; ++o) { const auto s = T(); if ((o + i) % 2) { const auto r = a.addFrame({b, W, H, W * 4}, ha, i * 120); wa += r.status != A::TrackStatus::Placed || r.position != pos; da = std::chrono::duration<double, std::milli>(T() - s).count(); } else { const auto r = n.addFrame({b, W, H, W * 4}, hn, i * 120); wn += r.status != N::TrackStatus::Placed || r.position != pos; dn = std::chrono::duration<double, std::milli>(T() - s).count(); } }
      if (i > 1) { ma.push_back(da); mn.push_back(dn); }
    }
    std::sort(ma.begin(), ma.end()); std::sort(mn.begin(), mn.end());
    printf("%s step %4d: nightly median %5.1f p90 %5.1f ms, change %5.1f %5.1f ms, not right %d %d\n", video ? "video" : "plain", step, ma[ma.size() / 2], ma[ma.size() * 9 / 10], mn[mn.size() / 2], mn[mn.size() * 9 / 10], wa, wn); fflush(stdout);
  }
}
