// pics SCALE BASEH FILM : whole auto-scroll captures of the test page at SCALE times its size, finished pictures of nightly and the change compared with the page (the video's own place left out)
#include "nn/src/core/ScrollTracker.h"
#define putgd putgd_b
#include "pr/src/core/ScrollTracker.h"
#undef putgd
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iterator>
#include <string>
#include <vector>
namespace A = putgd::scroll; namespace N = putgd_b::scroll;
static std::vector<uint8_t> slurp(const std::string& p) { std::ifstream f(p, std::ios::binary); return {std::istreambuf_iterator<char>(f), {}}; }
int main(int, char** argv) {
  const int Z = atoi(argv[1]), h0 = atoi(argv[2]), w0 = h0 == 540 ? 960 : 1000, W = w0 * Z, H = h0 * Z; const std::string name = argv[3];
  const auto page = slurp("rig/page.raw"); std::vector<uint8_t> film; int fw = 0, fh = 0; if (name != "none") { film = slurp("rig/films/" + name + ".raw"); int32_t d[2]; std::memcpy(d, film.data(), 8); fw = d[0]; fh = d[1]; }
  const int left = w0 - 28 - fw; const auto P = [&](int y) { return reinterpret_cast<const uint32_t*>(&page[size_t(y) * 4000]); };
  for (int rows : {22, 28, 33}) for (int step : {15, 25, 40, 75, 120, 240, 360}) for (int odd = 0; odd < 2; ++odd) {
    if (rows != 28 && step == 15) continue;
    const int whole = rows * 40 * Z, end = whole - H, top = (rows * 40 - 40 - fh), go = step * Z + odd; std::vector<uint32_t> px(size_t(W) * H);
    A::MemoryCanvas ca(W); N::MemoryCanvas cn(W); A::ScrollTracker a(ca); N::ScrollTracker n(cn); int pos = 0, rest = 0, sa = 0, sn = 0, ma = 0, mn = 0; long long la = 0, ln = 0;
    for (int i = 0; rest < 4; ++i) {
      int said = 0; if (i) { said = go; if (pos == end) { ++rest; if (rest > 1) said = 0; } pos = std::min(end, pos + go); }
      const int pic = (i * 3 + rows + step) % 60;
      for (int y = 0; y < H; ++y) { const int s = (pos + y) / Z; const uint32_t* from = P(s); uint32_t* to = &px[size_t(y) * W]; for (int x = 0; x < W; ++x) to[x] = from[x / Z];
        if (fw && s >= top && s < top + fh) { const auto* f = reinterpret_cast<const uint32_t*>(&film[8 + (size_t(pic) * fh + (s - top)) * fw * 4]); for (int x = left * Z; x < (left + fw) * Z; ++x) to[x] = f[x / Z - left]; } }
      A::TrackerHint ha{i > 0, said, int(0.35 * said) + 4}; N::TrackerHint hn{i > 0, said, int(0.35 * said) + 4}; ha.driven = hn.driven = true; if (!i) { ha = {}; hn = {}; }
      const auto* b = reinterpret_cast<const uint8_t*>(px.data()); const auto ra = a.addFrame({b, W, H, W * 4}, ha, i * 120); const auto rn = n.addFrame({b, W, H, W * 4}, hn, i * 120);
      sa += ra.status == A::TrackStatus::Skipped; sn += rn.status == N::TrackStatus::Skipped; ma += ra.status == A::TrackStatus::Placed && ra.position != pos; mn += rn.status == N::TrackStatus::Placed && rn.position != pos; la = ra.position; ln = rn.position;
    }
    const auto b = reinterpret_cast<const uint8_t*>(px.data()); const A::FrameView va{b, W, H, W * 4}; const N::FrameView vn{b, W, H, W * 4};
    const bool wa = a.finish(&va).mismatched > 0, wn = n.finish(&vn).mismatched > 0;
    const auto look = [&](const auto& c, const char* who, int skipped, int misplaced, long long last, bool warned) {
      const long long from = c.top(), to = c.bottom(); long long bad = 0, compared = 0, worst = 0; const auto im = c.image(from, to);
      for (long long y = 0; y < to - from; ++y) { const long long at = from + y; const auto* r = reinterpret_cast<const uint32_t*>(&im[size_t(y) * W * 4]);
        const auto same = [&](long long s) { if (s < 0 || s >= whole) return false; const uint32_t* q = P(int(s / Z)); const bool f = fw && s / Z >= top && s / Z < top + fh; for (int x = 0; x < W; x += Z) { if (f && x / Z >= left - 1 && x / Z <= left + fw) continue; if ((r[x] ^ q[x / Z]) & 0xffffff) return false; } return true; };
        ++compared; if (!same(at)) { ++bad; long long k = 1; while (k < 5000 && !same(at + k) && !same(at - k)) ++k; worst = std::max(worst, k); } }
      const char* kind = bad ? (worst <= 4 * Z ? "SEAM" : "WRONG") : to - from == whole ? "RIGHT" : "SHORT";
      printf("%s x%d rows %d step %d %s %s%s height %lld of %d, bad rows %lld, worst %lld, frames skipped %d misplaced %d, last %lld of %d\n", name.c_str(), Z, rows, go, who, kind, warned ? " WARNED" : "", to - from, whole, bad, worst, skipped, misplaced, last, end);
    };
    look(ca, "nightly", sa, ma, la, wa); look(cn, "change", sn, mn, ln, wn); fflush(stdout);
  }
}
