// all FILM STRIDE PART PARTS : the captured pages, short steps and large steps beside one film
#include "rig4.h"
struct F { long long t; int at; TrackerHint h; };
static TrackerHint hint(int o, int u) { TrackerHint h{true, o, u}; h.driven = true; return h; }
static void run(Rig& rig, const char* name, int phase, const std::vector<F>& seq) {
  if (const char* o = getenv("ONLY")) if (std::string(name) + " " + std::to_string(phase) != o) return;
  MemoryCanvas canvas(W * SCALE); ScrollTracker tracker(canvas); int wrong = 0, skipped = 0; std::string s; TrackResult r;
  for (const F& f : seq) {
    if (getenv("ONLY")) fprintf(stderr, "--- true %d hint %d+-%d\n", f.at - seq[0].at, f.h.offset, f.h.uncertainty);
    TrackerHint h = f.h; h.offset *= SCALE; h.uncertainty *= SCALE; const int truth = big(f.at) - big(seq[0].at); r = tracker.addFrame(rig.frame(f.at, phase + int((f.t - seq[0].t) * 25 / 1000)), h, f.t);
    if (r.status == TrackStatus::Placed && r.position != truth) { ++wrong; char t[90]; std::snprintf(t, sizeof t, " [%d placed at %lld off %d conf %.2f]", truth, (long long)r.position, int(r.offset), r.confidence); s += t; }
    skipped += r.status == TrackStatus::Skipped;
  }
  const bool warned = tracker.finish().mismatched > 0;
  printf("%s phase %d %s%s skipped %d%s\n", name, phase, wrong ? "WRONG" : r.status == TrackStatus::Skipped ? "STOPPED" : skipped ? "MISSED" : "RIGHT", wrong && warned ? "-WARNED" : "", skipped, s.c_str());
}
int main(int argc, char** argv) {
  Rig rig(argv[1]); const int stride = atoi(argv[2]), part = atoi(argv[3]), parts = atoi(argv[4]), bigs = argc > 5 ? atoi(argv[5]) : 6; int k = 0; const TrackerHint none = [] { TrackerHint h; h.driven = true; return h; }();
  const auto mine = [&] { return k++ % parts == part; };
  for (int phase = 0; phase < 60; phase += stride) {
    rig.rows = 22; for (int lost = 10; lost <= 120; lost += 22) if (mine()) run(rig, ("page22." + std::to_string(lost)).c_str(), phase, {{115223, 0, {}}, {115827, lost, none}, {116770, 126, none}, {116877, 156, hint(63, 67)}, {117226, 160, hint(15, 19)}});
    rig.rows = 23; for (int lost : {20, 60, 100}) if (mine()) run(rig, ("page23." + std::to_string(lost)).c_str(), phase, {{130833, 0, {}}, {131974, lost, none}, {133162, 121, none}, {133285, 190, hint(60, 64)}, {133554, 200, hint(34, 38)}, {133637, 200, hint(0, 0)}, {134036, 200, hint(0, 0)}});
    rig.rows = 25; if (mine()) run(rig, "page25", phase, {{182716, 0, {}}, {183246, 2, none}, {183533, 119, hint(1, 5)}, {183652, 120, hint(58, 62)}});
    rig.rows = 28; if (mine()) run(rig, "page28", phase, {{238811, 0, {}}, {239298, 7, none}, {239363, 16, hint(3, 7)}, {239470, 94, hint(4, 8)}, {239545, 120, hint(39, 43)}, {239638, 120, hint(13, 17)}, {239722, 120, hint(0, 4)}, {240173, 167, hint(136, 52)}, {240258, 243, hint(56, 24)}, {240368, 360, hint(0, 4)}, {240812, 361, hint(190, 70)}, {240876, 369, hint(0, 4)}, {240963, 395, hint(0, 4)}, {241040, 400, hint(0, 4)}});
    const struct { const char* n; int rows, from, to; TrackerHint h; } steps[] = {{"4px", 22, 156, 160, {true, 15, 19}}, {"10px", 23, 190, 200, {true, 34, 38}}, {"1px", 25, 119, 120, {true, 58, 62}}, {"1pxoff", 28, 360, 361, {true, 190, 70}}, {"402down", 26, 70, 472, {true, 402, 144}}, {"301up", 20, 311, 10, {true, -301, 109}}};
    for (const auto& s : steps) { rig.rows = s.rows; if (mine()) run(rig, (std::string("step.") + s.n).c_str(), phase, {{0, s.from, {}}, {120, s.to, s.h}}); }
  }
  const char* kinds[] = {"exact", "late", "ahead", "zero"};
  for (int rows : {20, 26, 33}) for (int phase = 0; phase < 60; phase += rig.fw ? std::min(60, stride * bigs) : 60) for (int d : {41, 80, 120, 163, 200, 240, 301, 320, 360, 402, 440, 480, 500}) for (int kind = 0; kind < 4; ++kind) for (int back = 0; back < 2; ++back) {
    rig.rows = rows; const int start = back ? 80 + d : 0, sign = back ? -1 : 1; int at[] = {start, start + sign * 30, start + sign * 70, 0, 0}; if (at[0] > 600) continue;
    at[3] = at[2] + sign * d; if (at[3] < 0 || at[3] > 600) continue; at[4] = at[3]; if (!mine()) continue;
    std::vector<F> seq; long long t = 1000; for (int i = 0; i < 5; ++i, t += 110) { const int step = i ? std::abs(at[i] - at[i - 1]) : 0, said = kind == 0 ? step : kind == 1 ? step / 2 : kind == 2 ? step * 3 / 2 : i == 3 ? 0 : step; seq.push_back({t, at[i], i ? hint(sign * said, int(0.35 * said) + 4) : TrackerHint{}}); }
    char n[80]; std::snprintf(n, sizeof n, "big rows%d %s %d", rows, kinds[kind], sign * d); run(rig, n, phase, seq);
  }
}
