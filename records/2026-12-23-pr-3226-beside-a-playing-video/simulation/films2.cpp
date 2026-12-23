// films : writes the test videos, 60 pictures each, as films/NAME.raw (width, height as int32, then RGBA).
// To develop with: real (from the captures), soft, cuts, still, grain. Held back until the rule is final: dark, pan.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <iterator>
#include <string>
#include <vector>
struct Film { int w, h; std::vector<uint8_t> px; Film(int a, int b) : w(a), h(b), px(size_t(a) * b * 4 * 60, 255) {}
  uint8_t* at(int i, int x, int y) { return &px[((size_t(i) * h + y) * w + x) * 4]; }
  void set(int i, int x, int y, double r, double g, double b) { auto* p = at(i, x, y); p[0] = uint8_t(std::clamp(r, 0., 255.)); p[1] = uint8_t(std::clamp(g, 0., 255.)); p[2] = uint8_t(std::clamp(b, 0., 255.)); }
  void save(const char* n) { std::string s = std::string("films/") + n + ".raw"; FILE* f = fopen(s.c_str(), "wb"); int32_t d[2] = {w, h}; fwrite(d, 4, 2, f); fwrite(px.data(), 1, px.size(), f); fclose(f); } };
static uint32_t hash(int x, int y, int s) { uint32_t h = uint32_t(x) * 374761393u + uint32_t(y) * 668265263u + uint32_t(s) * 2246822519u; h = (h ^ (h >> 13)) * 1274126177u; return h ^ (h >> 16); }
static double rnd(int x, int y, int s) { return (hash(x, y, s) & 0xffff) / 65535.0; }
static double noise(double x, double y, int s) { const int a = int(std::floor(x)), b = int(std::floor(y)); double u = x - a, v = y - b; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v);
  return (rnd(a, b, s) * (1 - u) + rnd(a + 1, b, s) * u) * (1 - v) + (rnd(a, b + 1, s) * (1 - u) + rnd(a + 1, b + 1, s) * u) * v; }
static double cloud(double x, double y, int s, double size) { double r = 0, w = 0.5; for (int o = 0; o < 5; ++o, w /= 2, size /= 2) r += w * noise(x / size, y / size, s + o * 7); return r / 0.97; }
// A scene like a photo: sky, hills, houses with edges and windows, all with some texture.
static void scene(double x, double y, int s, double* c) {
  const double hill = 95 + 60 * noise(x / 90, 0, s) + 18 * noise(x / 14, 3, s), t = cloud(x, y, s + 90, 26), tone = 40 * rnd(1, s, 5) - 20;
  if (y < hill) { const double k = cloud(x, y * 2, s + 50, 90); c[0] = 90 + 130 * k + tone; c[1] = 130 + 100 * k; c[2] = 215 + 30 * k - tone; }
  else { c[0] = 40 + 90 * t + tone; c[1] = 70 + 110 * t; c[2] = 30 + 60 * t - tone; }
  const int lot = int(std::floor(x / 58)); const double u = x - lot * 58, top = 120 + 60 * rnd(lot, s, 11);
  if (rnd(lot, s, 12) < 0.6 && u > 6 && u < 50 && y > top && y < 232) { const double b = 90 + 130 * rnd(lot, s, 13) + 25 * t; c[0] = b; c[1] = b * (0.7 + 0.3 * rnd(lot, s, 14)); c[2] = b * 0.7; if (int(u) % 14 < 7 && int(y - top) % 18 > 8) c[0] = c[1] = c[2] = 35 + 160 * (rnd(lot, int(u) / 14 + 9 * (int(y - top) / 18), s) < 0.3); }
}
int main() {
  { Film m(432, 240); for (int i = 0; i < 60; ++i) { const double z = 1 + 0.01 * i; for (int y = 0; y < 240; ++y) for (int x = 0; x < 432; ++x) { double c[3]; scene((x - 180) / z + 3100, (y - 110) / z + 130, 61, c); if (y > 196 && y < 222 && x > 90 && x < 342 && hash(x / 3 % 60, (y - 196) / 4, i / 25) % 5 < 2) c[0] = c[1] = c[2] = 250; m.set(i, x, y, c[0], c[1], c[2]); } } m.save("zoom"); }
  { Film m(560, 315); for (int i = 0; i < 60; ++i) for (int y = 0; y < 315; ++y) for (int x = 0; x < 560; ++x) { double r = 120, g = 200, b = 235; if (y > 230) { r = 95; g = 180; b = 70; } for (int l = 0; l < 6; ++l) { const double lx = std::fmod(90.0 * l + (6 + 3 * l) * i, 640) - 40, ly = 215 - 30 * l + 40 * std::abs(std::sin(i * 0.25 + l)); if (std::hypot(x - lx, y - ly) < 16 + 5 * l) { r = 255 * rnd(l, 1, 9); g = 255 * rnd(l, 2, 9); b = 255 * rnd(l, 3, 9); if (std::hypot(x - lx - 5, y - ly + 5) < 5) r = g = b = 20; } } m.set(i, x, y, r, g, b); } m.save("cartoon"); }
}
