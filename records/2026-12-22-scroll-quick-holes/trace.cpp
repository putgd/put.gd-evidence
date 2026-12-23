#include "core/ScrollTracker.h"
#include <execinfo.h>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <vector>
using namespace putgd::scroll;
struct Buf { int w = 0, h = 0; std::vector<uint8_t> px; FrameView view() const { return {px.data(), w, h, std::ptrdiff_t(w) * 4}; } };
static Buf load(const char* f) { std::ifstream s(f, std::ios::binary); Buf b; s >> b.w >> b.h; s.get(); b.px.resize(size_t(b.w) * b.h * 4); s.read((char*)b.px.data(), std::streamsize(b.px.size())); if (!s) std::exit(2); return b; }
static int now = -1, X = 350; static long long R = 0;
struct Trace : TrackerCanvas { MemoryCanvas m; explicit Trace(int w) : m(w) {}
  void writeSpan(long long row, int a, int b, const uint8_t* p) override { m.writeSpan(row, a, b, p); if (row != R || X < a || X >= b) return; const uint8_t* q = p + size_t(X - a) * 4; std::printf("WRITE frame %d cols %d-%d value %d,%d,%d\n", now, a, b, q[2], q[1], q[0]); std::fflush(stdout); void* s[12]; const int n = backtrace(s, 7); for (int i = 1; i < n; ++i) std::printf("AT %p\n", (void*)((char*)s[i] - 1)); std::fflush(stdout); }
  bool readRow(long long r, uint8_t* p) const override { return m.readRow(r, p); } long long top() const override { return m.top(); } long long bottom() const override { return m.bottom(); } };
int main(int argc, char** v) { const Buf p = load(v[1]); const int H = 950; X = std::atoi(v[2]); const int row = std::atoi(v[3]); const int first = std::atoi(v[4]); R = row - first; const uint8_t* t = &p.px[(size_t(row) * p.w + X) * 4]; std::printf("PAGE %d,%d,%d at row %d col %d\n", t[2], t[1], t[0], row, X);
  Trace c(p.w); ScrollTracker k(c); long long q = 0; for (int i = 4; i < argc; ++i) { now = std::atoi(v[i]); Buf f{p.w, H, std::vector<uint8_t>(p.px.begin() + size_t(now) * p.w * 4, p.px.begin() + size_t(now + H) * p.w * 4)}; const auto r = k.addFrame(f.view(), {}, q += 100); std::printf("FRAME %d placed at %lld\n", now, (long long)r.position + first); } now = -2; k.finish(); }
