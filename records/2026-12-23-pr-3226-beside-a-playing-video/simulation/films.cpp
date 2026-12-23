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
  { std::ifstream f("film.raw", std::ios::binary); std::vector<uint8_t> d{std::istreambuf_iterator<char>(f), {}}; Film m(432, 240); std::memcpy(m.px.data(), d.data(), std::min(d.size(), m.px.size())); m.save("real"); }
  { Film m(432, 240); for (int i = 0; i < 60; ++i) for (int y = 0; y < 240; ++y) for (int x = 0; x < 432; ++x) { double v[3]; for (int c = 0; c < 3; ++c) v[c] = 128 + 110 * std::sin(x * 0.045 + i * (0.5 + 0.2 * c)) * std::cos(y * 0.06 - i * 0.3 + c); m.set(i, x, y, v[0], v[1], v[2]); } m.save("soft"); }
  { Film m(432, 240); for (int i = 0; i < 60; ++i) { const int s = 100 + i / 4; const double z = 1 + 0.012 * (i % 4), dx = 3.0 * (i % 4) * (rnd(s, 1, 1) - 0.5); for (int y = 0; y < 240; ++y) for (int x = 0; x < 432; ++x) { double c[3]; scene((x - 216) / z + 216 + dx + 1000 * rnd(s, 2, 2), (y - 120) / z + 120, s, c); m.set(i, x, y, c[0], c[1], c[2]); } } m.save("cuts"); }
  { Film m(320, 180); for (int i = 0; i < 60; ++i) for (int y = 0; y < 180; ++y) for (int x = 0; x < 320; ++x) { double c[3]; scene(x, y + 40, 7, c); const double hx = 170 + 9 * std::sin(i * 0.21), hy = 92 + 4 * std::sin(i * 0.37), r = std::hypot((x - hx) / 34, (y - hy) / 44); if (r < 1) { const double k = 40 * cloud(x - hx, y - hy, 3, 12); c[0] = 175 + k; c[1] = 130 + k; c[2] = 105 + k; if (std::hypot((x - hx) / 13, (y - hy - 20) / (2 + 6 * std::abs(std::sin(i * 0.9)))) < 1) { c[0] = 70; c[1] = 20; c[2] = 25; } } if (y > 172) { c[0] = x < i * 320 / 60 ? 220 : 60; c[1] = c[2] = x < i * 320 / 60 ? 30 : 60; } m.set(i, x, y, c[0], c[1], c[2]); } m.save("still"); }
  { Film m(432, 240); for (int i = 0; i < 60; ++i) for (int y = 0; y < 240; ++y) for (int x = 0; x < 432; ++x) { double c[3]; const int s = 300 + i / 20; scene(x + 0.6 * (i % 20) + 500, y, s, c); const double n = 46 * (rnd(x, y, 1000 + i) + rnd(x, y, 5000 + i) - 1); m.set(i, x, y, c[0] * 0.8 + n, c[1] * 0.8 + n, c[2] * 0.8 + n); } m.save("grain"); }
  { Film m(432, 240); for (int i = 0; i < 60; ++i) for (int y = 0; y < 240; ++y) for (int x = 0; x < 432; ++x) { const double k = 16 * cloud(x, y, 21, 60) + 3 * cloud(x + 2.0 * i, y, 22, 20); double r = k, g = k, b = k + 6; for (int l = 0; l < 4; ++l) { const double lx = 60 + 95 * l + 26 * std::sin(i * 0.11 + l * 2), ly = 70 + 28 * l + 12 * std::cos(i * 0.17 + l), q = std::hypot(x - lx, y - ly), v = 190 * std::exp(-q * q / (l % 2 ? 90 : 500)) * (0.75 + 0.25 * std::sin(i * 0.7 + l)); r += v; g += v * 0.8; b += v * 0.5; } if (y < 28 || y > 211) r = g = b = 0; m.set(i, x, y, r, g, b); } m.save("dark"); }
  { Film m(480, 270); for (int i = 0; i < 60; ++i) for (int y = 0; y < 270; ++y) for (int x = 0; x < 480; ++x) { double c[3]; scene(x + 4.0 * i + 2000, y + 20 * std::sin(i * 0.1), 41, c); m.set(i, x, y, c[0], c[1], c[2]); } m.save("pan"); }
}
