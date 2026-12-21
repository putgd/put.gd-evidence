// #2708: run the probe's lose-and-scroll-back case through the real ScrollSession to Done
// and compare the saved image with the page. Offline: no desktop, no put.gd process.
#define main probeMain
#include "probe.cpp"
#undef main
#include "record/ScrollSession.h"
#include <cstdlib>
#include <atomic>
#include <set>
using namespace putgd::record;
struct Replay : RunInjector, RunFrames, RunClock, SessionCanvas {
  MemoryCanvas c{kPageW}; const std::vector<Buf>* f = nullptr; size_t pos = 0; int gap = 700; int64_t t = 0, next = 0; bool first = true;
  std::atomic<bool> stop{false}, discard{false};
  int64_t nowMs() override { return t; }
  void sleepMs(int n) override { t += n; }
  bool movePointer(int, int) override { return true; }
  bool scroll(int) override { return true; }
  std::optional<RunFrame> freshFrame(int) override { return RunFrame{(*f)[pos].view(), t}; }
  std::optional<RunFrame> nextFrame(int ms) override {
    t += ms; if (t < next) return {};
    if (first) { first = false; next = t + gap; return freshFrame(0); }
    if (pos + 1 >= f->size()) { stop = true; return {}; }
    ++pos; next = t + gap; return freshFrame(0);
  }
  void clear() override { c = MemoryCanvas(kPageW); }
  long long top() const override { return c.top(); }
  long long bottom() const override { return c.bottom(); }
  bool readRow(long long y, uint8_t* p) const override { return c.readRow(y, p); }
  void writeSpan(long long y, int a, int b, const uint8_t* p) override { c.writeSpan(y, a, b, p); }
};
int one(int num, int den, Content content, const char* name, const std::vector<int>& at); int runAll();
int main(int argc, char** argv) {
  // done <num> <den> <gap ms> <frames back before Done> <image out or -> [v]
  // done all: every probe case to its last frame, one line each
  if (argc == 2) return runAll();
  const int num = atoi(argv[1]), den = atoi(argv[2]), gap = atoi(argv[3]), back = atoi(argv[4]); const bool verbose = argc > 6;
  const FracPage page = makeFracPage(Content::LabelsOnly, kPageW, 200, num, den);
  std::vector<int> at{400, 420, 5000, 5037, 5074, 5111}; for (int i = 0; i < back; ++i) at.push_back(460 - i);
  std::vector<Buf> frames; for (int s : at) frames.push_back(page.frame(s, 800));
  Replay s; s.f = &frames; s.gap = gap;
  SessionOptions o; o.tracker.maxOutputRows = 30000;
  std::string state = "waiting", by = "none"; int wrongFrames = 0;
  o.onFrame = [&](const TrackResult& r, const TrackerHint&, int64_t) {
    const double truth = page.physical(at[s.pos]) - page.physical(400);
    const bool placed = r.state != TrackState::Lost && r.status != TrackStatus::Skipped && s.pos != 0;
    const bool bad = placed && std::fabs(double(r.position) - truth) > 1.0; wrongFrames += bad;
    if (verbose) std::printf("frame %zu scroll %d %s state=%s pos=%lld true=%.2f%s\n", s.pos, at[s.pos], putgd::scroll::toString(r.status), putgd::scroll::toString(r.state), r.position, truth, bad ? " WRONG" : "");
  };
  o.onProgress = [&](const SessionProgress& p) { state = putgd::record::toString(p.state); by = putgd::record::toString(p.pausedBy); if (verbose) std::printf("  bar state=%s pausedBy=%s height=%lld\n", state.c_str(), by.c_str(), p.height); };
  ScrollSession session(s, s, s, s, o);
  std::string atDone; const auto end = session.run(s.stop, s.discard); const auto z = session.stats();
  // Every saved row against the page: a pixel is right if it shows the page within half a
  // physical row of where the row says it is (each quarter/half-pixel phase in that range).
  // A row is wrong when more than 1% of its pixels are not.
  long long wrong = 0, outside = 0, wrongInside = 0; const long long trueTop = 0, trueBottom = llround(page.physical(back ? 460 : 420) - page.physical(400)) + 800;
  std::vector<uint8_t> row(size_t(kPageW) * 4); FILE* img = std::strcmp(argv[5], "-") ? std::fopen(argv[5], "wb") : nullptr;
  if (img) std::fprintf(img, "P6\n%d %lld\n255\n", kPageW, z.bottom - z.top);
  std::string runs; long long runStart = -1; auto flush = [&](long long y) { if (runStart != -1) { runs += " " + std::to_string(runStart - z.top) + "-" + std::to_string(y - 1 - z.top); runStart = -1; } };
  for (long long y = z.top; y < z.bottom; ++y) {
    if (!s.readRow(y, row.data())) return 5;
    if (img) for (int x = 0; x < kPageW; ++x) { uint8_t p[3] = {row[size_t(x) * 4 + 2], row[size_t(x) * 4 + 1], row[size_t(x) * 4]}; std::fwrite(p, 1, 3, img); }
    std::vector<uint8_t> ok(size_t(kPageW), 0);
    for (int d = -(den / 2); d <= den / 2; ++d) { const Buf t = page.frameAtUnits((long long)num * 400 + den * y + d, 1); for (int x = 0; x < kPageW; ++x) { bool m = true; for (int c = 0; c < 3; ++c) m &= std::abs(int(t.px[size_t(x) * 4 + c]) - int(row[size_t(x) * 4 + c])) <= 3; ok[size_t(x)] |= m; } }
    const bool out = y < trueTop || y >= trueBottom; const int badPx = int(std::count(ok.begin(), ok.end(), 0)); const bool bad = badPx > kPageW / 100;
    outside += out; wrong += bad || out; wrongInside += bad && !out;
    if (bad || out) { if (runStart == -1) runStart = y; } else flush(y);
  }
  flush(z.bottom); if (img) std::fclose(img);
  std::printf("%d/%d gap=%d back=%d lastScroll=%d end=%s lastState=%s pausedBy=%s endedLost=%d foundAgain=%d height=%lld top=%lld trueSpan=0..%lld wrongFrames=%d wrongRows=%lld (never on screen %lld, inside %lld) placed=%d skipped=%d runs:%s\n", num, den, gap, back, at.back(), putgd::record::toString(end), state.c_str(), by.c_str(), z.endedLost, z.foundAgain, z.bottom - z.top, z.top, trueBottom, wrongFrames, wrong, outside, wrongInside, z.placed, z.skipped, runs.c_str());
}

struct Score { long long wrong = 0, outside = 0; };
int one(int num, int den, Content content, const char* name, const std::vector<int>& at) {
  const FracPage page = makeFracPage(content, kPageW, 200, num, den);
  std::vector<Buf> frames; for (int s : at) frames.push_back(page.frame(s, 800));
  Replay s; s.f = &frames; SessionOptions o; o.tracker.maxOutputRows = 30000;
  std::string state; o.onProgress = [&](const SessionProgress& p) { state = putgd::record::toString(p.state); };
  ScrollSession session(s, s, s, s, o); session.run(s.stop, s.discard); const auto z = session.stats();
  // The page positions the frames showed: rows outside all of them were never on screen.
  auto shown = [&](long long y) { for (int a : at) { const double d = page.physical(a) - page.physical(at[0]); if (y >= std::floor(d) && y < std::ceil(d) + 800) return true; } return false; };
  long long wrong = 0, outside = 0; std::vector<uint8_t> row(size_t(kPageW) * 4);
  for (long long y = z.top; y < z.bottom; ++y) {
    if (!s.readRow(y, row.data())) return 5;
    std::vector<uint8_t> ok(size_t(kPageW), 0);
    for (int d = -(den / 2); d <= den / 2; ++d) { const Buf t = page.frameAtUnits((long long)num * at[0] + den * y + d, 1); for (int x = 0; x < kPageW; ++x) { bool m = true; for (int c = 0; c < 3; ++c) m &= std::abs(int(t.px[size_t(x) * 4 + c]) - int(row[size_t(x) * 4 + c])) <= 3; ok[size_t(x)] |= m; } }
    const bool out = !shown(y), bad = int(std::count(ok.begin(), ok.end(), 0)) > kPageW / 100; outside += out; wrong += bad || out;
  }
  std::printf("%d/%d|%s|height=%lld|wrongRows=%lld|neverOnScreen=%lld|bar=%s|endedLost=%d|foundAgain=%d\n", num, den, name, z.bottom - z.top, wrong, outside, state.c_str(), z.endedLost, z.foundAgain);
  return 0;
}
int runAll() {
  const int sc[4][2] = {{1, 1}, {5, 4}, {3, 2}, {7, 4}};
  auto go = [&](Content c, const int* s, const std::string& n, std::vector<int> f, const std::vector<int>& b) { for (int i = 0; i < 4; ++i) f.push_back(5000 + 37 * i); f.insert(f.end(), b.begin(), b.end()); one(s[0], s[1], c, n.c_str(), f); };
  for (auto c : {Content::GtkRuler, Content::LabelsOnly}) for (auto& s : sc) {
    const std::string p = c == Content::GtkRuler ? "ruler " : "labels ";
    go(c, s, p + "same place", {400, 420}, {420, 420, 420, 420});
    for (int st : {120, 53, 60, 40}) { std::vector<int> f, b; for (int i = 0; i < 6; ++i) f.push_back(400 + st * i); for (int i = 12; i >= 0; --i) b.push_back(400 + st * i); go(c, s, p + "notch " + std::to_string(st), f, b); }
    { std::vector<int> f, b; for (int i = 0; i < 6; ++i) f.push_back(400 + int(std::floor(i * 85.67 + 1e-9))); for (int i = 12; i >= 0; --i) b.push_back(400 + int(std::floor(i * 85.67 + 1e-9))); go(c, s, p + "GTK notch 85.67", f, b); }
    { std::vector<int> b; for (int i = 60; i >= 0; --i) b.push_back(400 + i); go(c, s, p + "smooth back, 1 px a frame", {400, 420}, b); }
    { std::vector<int> b; for (int i = 20; i >= -2; --i) b.push_back(400 + 7 * i); go(c, s, p + "smooth back, 7 px a frame", {400, 420}, b); }
  }
  return 0;
}
