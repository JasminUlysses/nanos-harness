"""Reproduce the descriptive statistics in the Nanos technical report.
Python 3.10+ and the standard library. Default input is the portable set of CSVs.
Use --archives PATH_TO_OUTPUTS to also compare with the original private archives.
"""
from pathlib import Path
from statistics import median
from collections import defaultdict
from argparse import ArgumentParser
import csv, json, hashlib, zipfile
here = Path(__file__).resolve().parent
MiB = 2**20

def read(name):
    with (here/name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def digest(x):
    return hashlib.sha256(json.dumps(x, separators=(',',':'), sort_keys=True,
                                     ensure_ascii=False).encode()).hexdigest()

def archive_rows(root):
    """No inference. Read only the two historical archives. Omit text and host paths."""
    def records(lab, a, b, tag, ix):
        result=[]
        for side,run in zip("AB",[a,b]):
            item, = [v for v in run["results"] if v["tag"]==tag]
            stats = item["timings"]
            n = run["nativeLast"]
            m = run["summary"]["total"]
            assert run["outcome"]=="finished" and not run["externalStop"]
            assert len(item["probs"])==len(item["ids"])==stats["predicted_n"]
            assert all(len(p["top_logprobs"])==2 for p in item["probs"])
            assert stats["cache_n"]==0 and not n["failed"]
            item_row=dict(study=lab, pair=ix, prompt=tag, side=side, run=run["arg"].split("/")[0],
                prompt_tokens=stats["prompt_n"], output_tokens=len(item["ids"]),
                decode_tps=stats["predicted_per_second"], first_ms=item["ticks"][0],
                wall_ms=item["wall"], gap95_ms=item["p95"], read_bytes=item["read"],
                rss_peak_mib=m["rssPeak"]/MiB, available_min_mib=m["availMin"]/MiB,
                tokens_sha256=digest(item["ids"]), scores_sha256=digest(item["probs"]))
            # A subset of r87 processes ran two prompts. Never assign process-final
            # counters to an individual prompt in that study.
            for label, field in [("decode_read_bytes","decodeRead"),("prefill_read_bytes","prefillRead"),
                                ("decode_wait_us","decodeWaitUs"),("prefill_wait_us","prefillWaitUs"),
                                ("vram_up_bytes","l2Up"),("vram_down_bytes","l2Down"),
                                ("examined_slots","inspected")]:
                item_row[label]=n.get(field,0) if lab.startswith("88") else ""
            item_row["process_private_peak_mib"]=m["privateMax"]/MiB if lab.startswith("88") else ""
            if lab.startswith("88"):
                assert item_row["read_bytes"]==n["requestRead"]==n["decodeRead"]+n["prefillRead"]
                assert n["observer"]==n["adaptive"]==0
            result.append(item_row)
        return result
    with zipfile.ZipFile(root/"r87/Nanos-r87-evidence.zip") as z:
        m=json.loads(z.read("r87-lab/metrics.json"))
        for study,key in [("87-package","hold"),("87-vram","video")]:
            for j,r in enumerate(m[key],1):
                x,y=[json.loads(z.read("r87-lab/"+r[k]+"/samples.json")) for k in ("a","b")]
                yield from records(study,x,y,r["tag"],j)
    with zipfile.ZipFile(root/"r88/Nanos-r88-evidence.zip") as z:
        rows=json.loads(z.read("engine-pairs.json"))
        lookup={r["arg"].split("/")[0]:r for r in rows}
        for study,l,r,count in [("88-vs86","ref","same",5),("88-vs87","old","new",5),
                               ("88-package","normal","extra",5),("88-vram","cpu","v",6)]:
            for n in range(1,count+1):
                a,b=(lookup[f"{k}-{n}"] for k in (l,r))
                prompt=a["results"][0]["tag"]
                yield from records(study,a,b,prompt,n)

def groups(rows):
    pairmap=defaultdict(dict)
    for r in rows:
        k=(r["study"],r["pair"],r["prompt"])
        assert r["side"] not in pairmap[k]
        pairmap[k][r["side"]]=r
    bystudy=defaultdict(list)
    for (study,i,case),m in pairmap.items():
        a,b=m["A"],m["B"]
        for k in ["prompt_tokens","output_tokens","tokens_sha256","scores_sha256"]:
            assert a[k]==b[k],(study,i,k)
        bystudy[study].append((a,b))
    return bystudy

def change(pairs,field):
    return [100*(float(b[field])/float(a[field])-1) for a,b in pairs]

def summarize(rows,turns):
    for study,pairs in groups(rows).items():
        shift=change(pairs,"decode_tps")
        print(f"\n{study}  pairs={len(shift)}, faster={sum(v>0 for v in shift)}, "
              f"matched positions={sum(int(a['output_tokens']) for a,b in pairs)}")
        for key in ["decode_tps","first_ms","wall_ms","gap95_ms","read_bytes",
                    "prefill_read_bytes","decode_read_bytes","decode_wait_us"]:
            if not pairs[0][0][key]: continue
            d=change(pairs,key)
            print(f"  {key:24s} {median(d):+7.2f}%  [{min(d):+.2f}, {max(d):+.2f}]")
        if study.startswith("88-"):
            for key in ["rss_peak_mib","process_private_peak_mib"]:
                v=median(float(b[key])-float(a[key]) for a,b in pairs)
                print(f"  {key:24s} {v:+7.2f} MiB")
        if study=="88-vram":
            print("  Host to GPU / GPU to host (sum of bytes)",
                  round(sum(int(b["vram_up_bytes"]) for a,b in pairs)/
                        sum(int(b["vram_down_bytes"]) for a,b in pairs),3))
            print("  Five distinct prompts, excluding repeat of hold1",
                  f"{median(shift[:5]):+.2f}%")
    # Secondary comparison only. The two groups ran in different time blocks.
    studies=groups(rows)
    cross=[(a,c) for (a,_),(c,_) in zip(studies["88-package"],studies["88-vram"])]
    assert len(cross)==5 and all(a["prompt"]==b["prompt"] and a["scores_sha256"]==b["scores_sha256"]
                                 and a["tokens_sha256"]==b["tokens_sha256"] for a,b in cross)
    print("\nExploratory cross-block median decode delta without VRAM",
          f"{median(change(cross,'decode_tps')):+.2f}%")
    follow=[v for v in turns if v["turn"] not in ("1","3")]
    print("\nSingle-call follow-ups",len(follow))
    print("  cached % of input",round(100*sum(int(v["cached"]) for v in follow)/
          sum(int(v["input"]) for v in follow),3))
    print("  median observed first fragment, s",median(float(v["first_s"]) for v in follow))
    print("  median prefill % of engine first interval",round(median(
          100*float(v["prefill_ms"])/float(v["engine_first_ms"]) for v in follow),3))
    print("  median delta in cumulative process reads, GiB",round(median(
          float(v["read_delta_bytes"])/2**30 for v in follow),3))
    print("  median prefill time per new token, ms",round(median(
          float(v["prefill_ms"])/int(v["new"]) for v in follow),3))

if __name__=="__main__":
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("--archives",type=Path)
    args=ap.parse_args()
    rows=read("pairs.csv")
    if args.archives:
        rebuilt=[{k:str(v) for k,v in r.items()} for r in archive_rows(args.archives)]
        assert rebuilt==rows,"The original archives and the paired extract differ."
        print("Original paired archives match extract.")
    summarize(rows,read("turns.csv"))
