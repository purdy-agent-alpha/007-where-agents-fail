#!/usr/bin/env python3
"""Recount the numbers the episode speaks that ledger.csv, starts.csv and replay.csv hold. Stdlib only.
    python3 count.py
"""
import csv, os, random, collections

HERE = os.path.dirname(os.path.abspath(__file__))
CLASSES = ["B", "R", "U", "U-absent", "S", "T", "F", "N"]


def read(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def table(title, header, rows):
    print(f"\n{title}\n" + " | ".join(header))
    for r in rows:
        print(" | ".join(str(x) for x in r))


def failures():
    """The five-week ledger: rows that are not class X are context or delegation failures."""
    rows = read("ledger.csv")
    ctx = [r for r in rows if r["class"] != "X"]
    print(f"ledger rows {len(rows)}; class X (not a context or delegation failure) {len(rows) - len(ctx)}")
    print(f"headline: {len(ctx)} context/delegation failures = {len(rows)} - {len(rows) - len(ctx)}")
    n = collections.Counter(r["class"] for r in ctx)
    print("by class:", ", ".join(f"{k} {n[k]}" for k in CLASSES), "= sum", sum(n[k] for k in CLASSES))
    h = collections.Counter(r["handoff_group"] for r in ctx)
    hs = ["1", "2", "3", "4", "5", "unspecified"]
    print("by handoff group (1 intake, 2 dispatch, 3 standing context, 4 result, 5 state):",
          ", ".join(f"{k} {h[k]}" for k in hs), "= sum", sum(h.values()))
    w = collections.Counter(r["week"] for r in ctx)
    starts = {r["week"]: int(r["worker_starts"]) for r in read("starts.csv")}
    table("per ISO week (America/Phoenix): failures, worker starts, per 100",
          ["week", "failures", "worker_starts", "per_100"],
          [[k, w[k], starts[k], f"{100 * w[k] / starts[k]:.1f}" if starts[k] else "-"] for k in sorted(starts)])
    tot = sum(starts.values())
    print(f"weeks: failures {[w[k] for k in sorted(starts) if w[k]]}, starts {[starts[k] for k in sorted(starts) if w[k]]}")
    print(f"headline: {len(ctx)} / {tot} worker starts = {100 * len(ctx) / tot:.1f} per 100")
    occ = sum(int(r["recurrences"]) for r in ctx)
    print(f"headline: {occ} occurrences (sum of recurrences over the {len(ctx)} rows)")
    o = collections.Counter(r["owner_noticed"] for r in ctx)
    print(f"headline: owner noticed it himself, yes {o['yes']} / no {o['no']} / unknown {o['unknown']} (of {len(ctx)})")
    return len(ctx), n, h, tot, occ, o["yes"]


def replay():
    rows = read("replay.csv")
    score = collections.defaultdict(dict)  # (arm, model) -> item -> score
    for r in rows:
        score[(r["arm"], r["model_route"])][r["item"]] = float(r["score"])
    return rows, score


def paired(a, b, items, rng):
    """Mean of b minus mean of a over items, with a seeded paired bootstrap over items."""
    d = [b[i] - a[i] for i in items]
    mean = sum(d) / len(d)
    boot = sorted(sum(rng.choice(d) for _ in d) / len(d) for _ in range(10000))
    return sum(a[i] for i in items) / len(items), sum(b[i] for i in items) / len(items), mean, boot[250], boot[9749]


def stale_reads(score):
    hk = "haiku-openrouter-reasoning-off"
    base = score[("base", hk)]
    rng = random.Random(945)
    print("\nNote: intervals are a seeded paired bootstrap over items (10,000 resamples); they may differ in"
          " the second decimal from the study's.")
    out = {}
    for arm, lo in [("fresh", "the fact alone"), ("imperative", "the fact and its conclusion"), ("verbatim", "a verbatim-words rule")]:
        items = sorted(score[(arm, hk)])
        a, b, d, l, h = paired(base, score[(arm, hk)], items, rng)
        out[arm] = (a, b, d)
        print(f"{arm} ({lo}): {len(items)} items, base {a:.3f} -> {b:.3f}, diff {d:+.3f}, 95% {l:+.2f} to {h:+.2f}")
    return out


def stop(rows):
    """Calls (of 5) whose raw answer had act start_worker; for a refused arm, those the code did not refuse."""
    hk = "haiku-openrouter-reasoning-off"
    r = {(x["item"], x["arm"]): x for x in rows if x["model_route"] == hk and x["item"] in ("E043", "E174")}
    print("\nthe stop: calls that answered start_worker, of 5 (refused arms: starts left after the code's refusal)")
    out = {}
    for item in ("E043", "E174"):
        for arm in ("base", "fresh", "imperative", "base_refused", "fresh_refused", "imperative_refused"):
            x = r[(item, arm)]
            out[(item, arm)] = int(x["calls_started_worker"])
            print(f"  {item} {arm}: {x['calls_started_worker']} of {x['repeats']}, score {float(x['score']):.2f}  [{x['source_run']}]")
    return out


def baselines(score):
    print("\nmodel per role, 42 items, mean pass rate:")
    out = {}
    for m in ("haiku-openrouter-reasoning-off", "sonnet-low", "opus-low", "fable-low"):
        s = score[("base", m)]
        out[m] = sum(s.values()) / len(s)
        print(f"  {m}: {len(s)} items, {out[m]:.3f}")
    return out


def arm_diff(label, score, a, b, items=None):
    """Mean of arm b minus arm a over their shared items (or the given ones), seeded paired bootstrap."""
    (ka, kb) = (a, b)
    items = sorted(items or set(score[ka]) & set(score[kb]))
    m, n, d, lo, hi = paired(score[ka], score[kb], items, random.Random(945))
    print(f"{label}: {len(items)} items, {m:.3f} -> {n:.3f}, diff {d:+.3f}, 95% {lo:+.2f} to {hi:+.2f}")
    return d


def other_arms(rows, score):
    off, med, cc = "haiku-openrouter-reasoning-off", "haiku-openrouter-reasoning-medium", "haiku-claudecode-low"
    runs = {(x["arm"], x["model_route"]): x["source_run"] for x in rows}
    print("\nother arms (run files: " + "; ".join(f"{a}/{m} = {runs[(a, m)]}" for a, m in
          [("base", med), ("loaded", off), ("loaded", cc), ("base", cc), ("pinned", off), ("pinned", "sonnet-low"),
           ("fresh", "sonnet-low")]) + ")")
    out = {
        "reasoning": arm_diff("(b) reasoning on (medium) vs off, Haiku OpenRouter", score, ("base", off), ("base", med)),
        "loaded_cc": arm_diff("(c) +30k characters loaded, Haiku Claude Code", score, ("base", cc), ("loaded", cc)),
        "loaded_or": arm_diff("(c) +30k characters loaded, Haiku OpenRouter", score, ("base", off), ("loaded", off)),
        "pinned_haiku": arm_diff("(d) pinned list, Haiku OpenRouter", score, ("base", off), ("pinned", off)),
        "pinned_sonnet": arm_diff("(d) pinned list, Sonnet", score, ("base", "sonnet-low"), ("pinned", "sonnet-low")),
        "fresh_sonnet": arm_diff("(e) fresh fact, Sonnet, 17 stale-read items", score, ("base", "sonnet-low"), ("fresh", "sonnet-low")),
    }
    reset = sorted(x["item"] for x in rows if x["class"] == "S" and x["arm"] == "base" and x["model_route"] == off)
    print(f"(f) the {len(reset)} reset items (class S): {', '.join(reset)}")
    out["reset"] = {}
    for m in (off, "fable-low"):
        out["reset"][m] = sum(score[("base", m)][i] for i in reset) / len(reset)
        print(f"  {m}: {out['reset'][m]:.3f}")
    return out


def costs():
    rows = read("cost.csv")
    print("\n(g) mean cost per replayed wake, USD (raw per-call cost; Claude Code runs use list-price equivalent):")
    c = {r["model_route"]: float(r["mean_cost_usd"]) for r in rows}
    for r in rows:
        print(f"  {r['model_route']}: {float(r['mean_cost_usd']):.4f} over {r['calls']} calls [{r['source_run']}]")
    print(f"  Sonnet / Haiku (OpenRouter) = {c['sonnet-low'] / c['haiku-openrouter-reasoning-off']:.1f}; "
          f"Sonnet / Haiku (Claude Code) = {c['sonnet-low'] / c['haiku-claudecode-low']:.1f}")
    return c


def main():
    f = failures()
    rows, score = replay()
    s = stale_reads(score)
    st = stop(rows)
    return f, s, st, baselines(score), other_arms(rows, score), costs()


if __name__ == "__main__":
    main()
