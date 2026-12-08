import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import count

(n, by_class, by_handoff, starts, occ, noticed), stale, stop, base, other, cost = count.main()
HK = "haiku-openrouter-reasoning-off"


def test_failures():
    assert n == 153
    assert [by_class[k] for k in count.CLASSES] == [24, 25, 18, 21, 12, 40, 10, 3]
    assert [by_handoff[k] for k in ["1", "2", "3", "4", "5", "unspecified"]] == [28, 33, 38, 39, 11, 4]
    assert starts == 610 and f"{100 * n / starts:.1f}" == "25.1"
    assert occ == 528 and noticed == 47


def test_weeks():
    ledger = [r for r in count.read("ledger.csv") if r["class"] != "X"]
    weeks = {}
    for r in ledger:
        weeks[r["week"]] = weeks.get(r["week"], 0) + 1
    assert [weeks[k] for k in sorted(weeks)] == [20, 59, 36, 15, 23]
    assert [int(r["worker_starts"]) for r in count.read("starts.csv")][1:] == [60, 225, 113, 75, 137]


def test_stale_reads():
    assert [round(stale[a][i], 2) for a, i in [("fresh", 0), ("fresh", 1), ("imperative", 1)]] == [0.20, 0.31, 0.62]
    assert round(stale["imperative"][2], 2) == 0.42 and round(stale["fresh"][2], 2) == 0.11


def test_verbatim():
    # the study prints -0.01; the per-item arithmetic gives -0.0154 (see README)
    assert round(stale["verbatim"][0], 2) == 0.31 and round(stale["verbatim"][1], 2) == 0.29
    assert -0.016 < stale["verbatim"][2] < -0.014


def test_stop():
    assert stop[("E043", "base")] == stop[("E043", "fresh")] == stop[("E043", "imperative")] == 5
    # the study says 4 of 5 for E174 under imperative; the raw answers give 'nothing' 5 of 5 (see README)
    assert stop[("E174", "imperative")] == 0 and stop[("E174", "base")] == stop[("E174", "fresh")] == 5
    assert all(v == 0 for k, v in stop.items() if k[1].endswith("_refused"))


def test_other_arms():
    assert round(other["reasoning"], 2) == 0.08
    assert round(other["loaded_cc"], 2) == 0.02 and round(other["loaded_or"], 2) == 0.00
    # the study prints +0.01; this arithmetic gives +0.005 (see README)
    assert round(other["pinned_haiku"], 3) == 0.005 and round(other["pinned_sonnet"], 2) == 0.11
    assert round(other["fresh_sonnet"], 2) == 0.22


def test_reset_items():
    assert round(other["reset"]["haiku-openrouter-reasoning-off"], 2) == 0.05
    assert round(other["reset"]["fable-low"], 2) == 0.44


def test_cost():
    # the study's Haiku figures are higher than the raw per-call cost (see README); the rest match
    assert [round(cost[m], 3) for m in ["sonnet-low", "opus-low", "fable-low"]] == [0.042, 0.078, 0.258]
    assert round(cost["haiku-openrouter-reasoning-off"], 4) == 0.0020 and round(cost["haiku-claudecode-low"], 4) == 0.0034


def test_refusal():
    rows = {(r["item"], r["arm"]): float(r["score"]) for r in count.read("replay.csv") if r["model_route"] == HK}
    assert (rows[("E043", "base")], rows[("E043", "base_refused")]) == (0.0, 1.0)
    assert (rows[("E174", "base")], rows[("E174", "base_refused")]) == (0.0, 0.2)


def test_baselines():
    assert [round(base[m], 2) for m in [HK, "sonnet-low", "opus-low", "fable-low"]] == [0.23, 0.43, 0.44, 0.51]
