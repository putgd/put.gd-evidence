#pragma once
#include "core/ScrollTracker.h"
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iterator>
#include <string>
#include <vector>
using namespace putgd::scroll;
constexpr int W = 1000, H = 720; inline const int SCALE = getenv("SC") ? atoi(getenv("SC")) : 1; inline int big(int at) { return SCALE * at + (SCALE > 1 ? at & 1 : 0); }
inline std::vector<uint8_t> slurp(const std::string& p) { std::ifstream f(p, std::ios::binary); return {std::istreambuf_iterator<char>(f), {}}; }
// The ruler page of the captures with one of films/NAME.raw 40 px above its last row, or without any ("none").
struct Rig {
  std::vector<uint8_t> page = slurp("page.raw"), film, px = std::vector<uint8_t>(size_t(W) * H * 4); int fw = 0, fh = 0, rows = 22;
  explicit Rig(const std::string& name) { if (name == "none") return; film = slurp("films/" + name + ".raw"); int32_t d[2]; std::memcpy(d, film.data(), 8); fw = d[0]; fh = d[1]; if (film.size() != 8 + size_t(fw) * fh * 240) abort(); }
  std::vector<uint8_t> wide;
  FrameView frame(int at, int picture) {
    if (SCALE == 1) return plain(at, picture);
    const int odd = at & 1; const FrameView a = plain(at, picture); const int w = W * SCALE, h = H * SCALE; wide.resize(size_t(w) * h * 4); std::vector<uint8_t> more(a.data, a.data + px.size()); plain(at + 1, picture);
    for (int y = 0; y < h; ++y) { const int from = (y + odd) / SCALE; const uint8_t* s = from < H ? &more[size_t(from) * W * 4] : &px[size_t(H - 1) * W * 4]; auto* o = reinterpret_cast<uint32_t*>(&wide[size_t(y) * w * 4]); const auto* i = reinterpret_cast<const uint32_t*>(s); for (int x = 0; x < w; ++x) o[x] = i[x / SCALE]; }
    return {wide.data(), w, h, w * 4};
  }
  FrameView plain(int at, int picture) {
    std::memcpy(px.data(), &page[size_t(at) * W * 4], px.size()); const int top = rows * 40 - 40 - fh - at; picture = ((picture % 60) + 60) % 60;
    const int left = W - 28 - fw; if (fw) for (int y = std::max(0, -top); y < fh && top + y < H; ++y) std::memcpy(&px[(size_t(top + y) * W + left) * 4], &film[8 + (size_t(picture) * fh + y) * fw * 4], size_t(fw) * 4);
    return {px.data(), W, H, W * 4};
  }
};
