#!/usr/bin/env python3
"""Daily performance check for EZOXIFY Shorts.

Input : the YouTube Analytics report JSON (body of ONE Zapier "Make API GET Request" call to
        https://youtubeanalytics.googleapis.com/v2/reports, dimensions=video), saved to a file.
Output: toon3d/performance.json (all videos, merged with title / hook / format from the logs)
        + a short plain-text report on stdout to use when choosing today's topic and hook.

Usage:  python3 tools/yt_stats.py --report /path/report.json --repo /path/repo [--today YYYY-MM-DD]
Never needs network access.
"""
import argparse, datetime, glob, json, os, statistics


def load_report(path):
    d = json.load(open(path))
    # accept: raw API body, Zapier {"results":[{"body":...}]}, or {"body":...}
    if isinstance(d, dict) and "results" in d:
        d = d["results"][0]
    if isinstance(d, dict) and "body" in d:
        d = d["body"]
    if isinstance(d, str):
        d = json.loads(d)
    if "rows" not in d and "error" in d:
        raise SystemExit(f"report error: {json.dumps(d['error'])[:300]}")
    cols = [c["name"] for c in d.get("columnHeaders", [])]
    out = {}
    for r in d.get("rows", []) or []:
        row = dict(zip(cols, r))
        out[row["video"]] = row
    return out


def load_logs(repo):
    vids = {}
    for f in ("log.json", "toon/log.json"):
        p = os.path.join(repo, f)
        if not os.path.exists(p):
            continue
        d = json.load(open(p))
        for e in d if isinstance(d, list) else d.get("videos", []):
            if isinstance(e, dict) and e.get("video_id"):
                vids[e["video_id"]] = e
    # hooks from saved 3D story scripts (line 1) — matched by date
    hooks = {}
    for f in sorted(glob.glob(os.path.join(repo, "toon3d/stories/*.json"))):
        try:
            s = json.load(open(f))
            lines = [l for t in s["takes"] for l in t["lines"]]
            hooks[os.path.basename(f)[:10]] = {"hook": lines[0]["text"], "ending": lines[-1]["text"],
                                               "file": os.path.relpath(f, repo)}
        except Exception:
            pass
    return vids, hooks


BUCKETS = {1: "Animal legends", 2: "What if…?", 3: "Secret of everyday things", 4: "Weird but true history",
           5: "Your body & brain", 6: "Kids who changed the world", 7: "Nature & space extremes"}


def bucket_of(e):
    """Curiosity Wheel bucket (playbook B0). Old entries without one are inferred."""
    if e.get("bucket"):
        return int(e["bucket"])
    if e.get("shape") in ("3d", "2d3d"):
        return 6 if any(w in (e.get("title") or "") for w in ("15-Year-Old", "16-Year-Old")) else 1
    if e.get("story"):
        return 4            # old hand-inked toon stories were absurd history
    return 3                # old "How it works" Shorts


def next_bucket(rows, today):
    """Least-recently-used bucket; never yesterday's; max 2 per bucket in the last 7 days; ties -> better % watched."""
    last, week, pct = {}, {}, {}
    for r in rows:
        b = r["bucket"]; d = r["date"] or ""
        last[b] = max(last.get(b, ""), d)
        try:
            if (today - datetime.date.fromisoformat(d)).days < 7: week[b] = week.get(b, 0) + 1
        except Exception:
            pass
        if r["views"]: pct.setdefault(b, []).append(r["avg_view_pct"] or 0)
    yesterday_b = max(rows, key=lambda r: r["date"] or "")["bucket"] if rows else None
    cands = [b for b in BUCKETS if b != yesterday_b and week.get(b, 0) < 2] or [b for b in BUCKETS if b != yesterday_b]
    med = {b: statistics.median(v) for b, v in pct.items()}
    cands.sort(key=lambda b: (last.get(b, ""), -med.get(b, 0)))
    return cands[0], last, week, med


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--today", default=datetime.date.today().isoformat())
    a = ap.parse_args()

    stats = load_report(a.report)
    vids, hooks = load_logs(a.repo)
    today = datetime.date.fromisoformat(a.today)

    rows = []
    for vid, e in vids.items():
        s = stats.get(vid, {})
        date = e.get("date", "")
        h = hooks.get(date, {}) if e.get("shape") == "3d" else {}
        views = s.get("views")
        row = {
            "video_id": vid, "date": date, "title": e.get("title") or e.get("topic"),
            "format": "3d" if e.get("shape") == "3d" else "2d3d" if e.get("shape") == "2d3d" else ("toon2d" if e.get("story") else "howitworks"),
            "duration": e.get("duration"), "hook": h.get("hook") or e.get("hook"), "ending": h.get("ending"),
            "story_file": h.get("file"), "topic_type": e.get("topic_type"), "experiment": e.get("experiment"),
            "bucket": bucket_of(e),
            "views": views, "avg_view_pct": round(s["averageViewPercentage"], 1) if s else None,
            "avg_view_sec": s.get("averageViewDuration"), "likes": s.get("likes"),
            "comments": s.get("comments"), "shares": s.get("shares"), "subs": s.get("subscribersGained"),
        }
        if views:
            row["likes_per_1k"] = round(1000 * (row["likes"] or 0) / views, 1)
            row["subs_per_1k"] = round(1000 * (row["subs"] or 0) / views, 1)
        try:
            age = (today - datetime.date.fromisoformat(date)).days
        except Exception:
            age = None
        row["age_days"] = age
        row["too_new"] = views is None and age is not None and age <= 3  # Analytics lags ~2-3 days
        rows.append(row)
    rows.sort(key=lambda r: r["date"] or "")

    three_d = [r for r in rows if r["format"] == "3d" and r["views"]]
    summ = {}
    if three_d:
        summ = {
            "n_3d_with_data": len(three_d),
            "median_views_3d": statistics.median(r["views"] for r in three_d),
            "median_avg_view_pct_3d": statistics.median(r["avg_view_pct"] for r in three_d),
            "median_likes_per_1k_3d": statistics.median(r["likes_per_1k"] for r in three_d),
        }
    out = {"updated": a.today, "source": "YouTube Analytics API (channel==MINE, dimensions=video)",
           "summary": summ, "videos": rows}
    p = os.path.join(a.repo, "toon3d/performance.json")
    json.dump(out, open(p, "w"), indent=1, ensure_ascii=False)

    # ---- compact report -------------------------------------------------------------
    def line(r):
        if r["views"] is None:
            tag = " (too new)" if r["too_new"] else " ⚠ MISSING — check the video is still public/live"
            return f"{r['date']} {r['title'][:46]:46s} | no data{tag}"
        return (f"{r['date']} {r['title'][:46]:46s} | {r['views']:>6} views | {r['avg_view_pct']:>5}% watched"
                f" | {r['likes_per_1k']:>5} likes/1k | {r['subs']} subs")

    print("== EZOXIFY performance (YouTube) ==")
    if summ:
        print(f"3D median: {summ['median_views_3d']:.0f} views, {summ['median_avg_view_pct_3d']:.0f}% watched,"
              f" {summ['median_likes_per_1k_3d']:.1f} likes/1k  (n={summ['n_3d_with_data']})")
    # style A/B test (since 2026-12-13): 2D+3D mix vs Blender 3D, same period only
    ab = {}
    for r in rows:
        if r["date"] >= "2026-12-13" and r["views"] and r["format"] in ("3d", "2d3d"):
            ab.setdefault(r["format"], []).append(r)
    if ab:
        print("\nSTYLE TEST since 2026-12-13 (median per style):")
        for f, rs in sorted(ab.items()):
            name = {"3d": "Blender 3D", "2d3d": "2D+3D mix"}[f]
            print(f"  {name:11s} n={len(rs)} | {statistics.median(x['views'] for x in rs):.0f} views | "
                  f"{statistics.median(x['avg_view_pct'] for x in rs):.0f}% watched | "
                  f"{statistics.median(x['likes_per_1k'] for x in rs):.1f} likes/1k | {sum((x['subs'] or 0) for x in rs)} subs")
    nb, last, week, med = next_bucket(rows, today)
    print("\nBY BUCKET (Curiosity Wheel — playbook B0): last used | videos in 7 days | median % watched")
    for b, name in BUCKETS.items():
        print(f"  {b}. {name:27s} {last.get(b, 'never'):10s} | {week.get(b, 0)} | " + (f"{med[b]:.0f}%" if b in med else "-"))
    print(f"TODAY'S BUCKET → {nb}. {BUCKETS[nb]}  (pick today's story inside this bucket; log \"bucket\": {nb})")
    print("\nLast 5 uploads:")
    for r in rows[-5:]:
        print("  " + line(r))
    ranked = sorted([r for r in rows if r["views"]], key=lambda r: (r["views"] * (r["avg_view_pct"] or 0)), reverse=True)
    print("\nTop 3 (views x % watched) — copy what these did:")
    for r in ranked[:3]:
        print("  " + line(r) + (f"\n      hook: {r['hook']}" if r.get("hook") else ""))
    best3d = [r for r in ranked if r["format"] == "3d" and r.get("story_file")]
    if best3d:
        b = best3d[0]
        print(f"\nTEMPLATE for today = best 3D video so far: {b['title']}\n  open {b['story_file']} and copy its"
              " STRUCTURE (line count, hook shape, where the reveal sits, shot rhythm, looping last line) —"
              " NOT its topic: the topic comes from TODAY'S BUCKET above.")
    exps = [r for r in rows if r.get("experiment") and r["views"]]
    if exps and summ:
        print("\nExperiments so far (vs 3D median views / % watched):")
        for r in exps[-6:]:
            v = "WIN" if (r["views"] > summ["median_views_3d"] or r["avg_view_pct"] > summ["median_avg_view_pct_3d"]) else "no gain"
            print(f"  {r['date']} {r['experiment'][:60]} -> {r['views']} views, {r['avg_view_pct']}% [{v}]")
    print("\nBottom 3 — avoid what these did:")
    for r in ranked[-3:]:
        print("  " + line(r) + (f"\n      hook: {r['hook']}" if r.get("hook") else ""))
    print("\nRules of thumb: >100% watched = people rewatch (loop works). <60% = hook/pace lost them."
          " likes/1k >15 = strong emotion. Views stuck near ~1k = the first 2 s/thumbnail frame is not"
          " stopping the swipe; views far above median = repeat that TYPE of story + hook shape.")
    print(f"\nWrote {os.path.relpath(p, a.repo)}")


if __name__ == "__main__":
    main()
