"""Recompute Nanos report 1.2, using local CSV files only. Python 3.9+."""
import csv
from pathlib import Path
from statistics import median

here = Path(__file__).resolve().parent

def rows(name):
    with (here / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def group(run):
    return [q for q in trials if q["run"] == str(run)]

def count(q):
    return int(q["steps"])

def duration(q):
    return float(q["last_ms"]) - float(q["first_ms"])

def rate(q):
    return count(q) * 1000 / duration(q)

def pooled(qs):
    return sum(map(count, qs)) * 1000 / sum(map(duration, qs))

def seconds(qs):
    return sum(float(q["end_ms"]) for q in qs) / 1000

def same(a, b):
    assert [r["task"] for r in a] == [r["task"] for r in b]
    return sum(x["output_sha256"] == y["output_sha256"] for x, y in zip(a, b))

trials = rows("runs.csv")
if __name__ == "__main__":
    for run in (15, 16, 17, 20):
        q = group(run)
        assert len(q) == 4 and all(int(r["engine_tokens"]) == 256 for r in q)
        print(f"Run {run}: pooled {pooled(q):.2f}, lowest {min(map(rate,q)):.2f} tok/s")
    val = [q for r in [15, 16, 17, 20] for q in group(r)]
    times = rows("arrivals.csv")
    early, windows, later = [], [], []
    for r in val:
        t = [float(v) for v in next(x for x in times if x["run"] == r["run"] and x["task"] == r["task"])["ms"].split()]
        assert t == sorted(t) and len(t) == count(r)+1
        assert t[0] == float(r["first_ms"]) and t[-1] == float(r["last_ms"])
        spans = [63000 / (b-a) for a,b in zip(t,t[63:])]
        early.append(t[63]-t[0])
        windows.extend(spans)
        later.extend(spans[64:])
    print("Validation:", sum(count(r)+1 for r in val), "observed IDs,", sum(int(r["engine_tokens"]) for r in val), "server tokens")
    print(f"Pooled {pooled(val):.2f}, range {min(map(rate,val)):.2f} to {max(map(rate,val)):.2f} tok/s")
    print("Minimum sampled RAM:",min(int(q["run_free_mib"]) for q in val),"MiB")
    print(f"First 64: {63000*len(val)/sum(early):.2f} tok/s, lowest rolling 64: {min(windows):.2f}")
    print(f"Windows at least 15 tok/s: {100*sum(w>=15 for w in windows)/len(windows):.2f}%, later minimum: {min(later):.2f}")
    print(f"Full ID streams only: {pooled([r for r in val if count(r)==255]):.2f} tok/s")
    for x,y in [(14,12),(18,15),(26,25),(23,24)]:
        a,b = group(x),group(y)
        matches = same(a,b)
        if (x,y) != (23,24):
            assert matches == len(a)
        print(f"{x} to {y}: {matches}/{len(a)} identical, {pooled(a):.2f} to {pooled(b):.2f} tok/s ({100*(pooled(b)/pooled(a)-1):+.1f}%)")
        print(f"  total: {seconds(a):.2f} to {seconds(b):.2f} s, saved {seconds(a)-seconds(b):.2f} s")
        print("  first-token sum:", *[round(sum(float(v['first_ms']) for v in g)/1000,2) for g in (a,b)])
    for t in group(25):
        print(f"{t['task']}: {rate(t):.2f} tok/s")
    print("Median over four 64-token probes:", round(median(map(rate,group(19))),2))
    for s in rows("counters.csv"):
        n = int(s["calls"])/40
        cpu = (float(s["cpu_job_us"])-float(s["prefill_us"]))/1000/n
        flag = float(s["flag_wait_us"])/1000/n
        hits = int(s["hits"])
        ratio = hits/(hits+int(s["misses"]))
        print(f"Run {s['run']}: {100*ratio:.2f}% hit, CPU {cpu:.2f} ms/step, flag {flag:.2f} ms/step")

