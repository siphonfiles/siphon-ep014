"""Episode 013 (documentary): "Where did Bernie Madoff's $65 billion go?" Thomas is the narrating voice only.
Illustrations are generated stills (no real people except the Commons photo of Madoff, credited on screen);
statements, money flows and recoveries are drawn in code. Built from ep012.py.
(ep012 header kept below for reference)
Episode 012 (documentary): "The Man Who Never Existed" - a composite romance-then-investment scam, 2019-2026.
Thomas only as the narrating voice, never on screen. The family speaks over photoreal stills (generated, fictional people, faces visible),
the scammer's chat and the fake app are drawn in code (ILLUSTRATIVE), the FBI/FTC facts are cards with sources.
No subtitles in the picture; the captions are separate SRT files.

Usage:
  python3 ep012.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E] [--list]
Guards: check_unique, check_no_flash, check_max_scene (<= 5 s, except the end card).
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine  # noqa: E402
import scenes as S  # noqa: E402
import scenes_ep005 as E  # noqa: E402
import scenes_ep006 as X  # noqa: E402
import scenes_ep009 as N  # noqa: E402
import scenes_ep012 as R  # noqa: E402
import scenes_ep013 as M  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep013", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0

OUTSIDE = {"b2_boston_window", "b3_federal_building", "d8_fbi_car_street", "e9_palm_beach_estate", "e6_beach_mansion",
           "d6_window_city_night"}
FOG = {}
_D = os.path.join(ROOT, "illustrations", "ep013")
LIGHTS = {}
if os.path.exists(os.path.join(_D, "lights.json")):
    LIGHTS = {k: tuple(v) for k, v in json.load(open(os.path.join(_D, "lights.json"))).items()}
REJECTED = set()
if os.path.exists(os.path.join(_D, "rejected.json")):
    REJECTED = set(json.load(open(os.path.join(_D, "rejected.json"))))
SUBS = {}           # a rejected picture -> the one used in its place
if os.path.exists(os.path.join(_D, "subs.json")):
    SUBS = json.load(open(os.path.join(_D, "subs.json")))


def _have(name):
    if name in REJECTED:
        return False
    return all(os.path.exists(os.path.join(_IMG, f)) for f in (f"{name}.jpg", f"{name}_depth.png"))


def il_params(name, move="in", **p):
    q = dict(name=name, move=move, warm=False)
    if name in OUTSIDE:
        q["motes"] = False
    if name in LIGHTS:
        x, y, r, mode = LIGHTS[name]
        q["flick"] = dict(lights=[dict(x=x, y=y, r=r, thr=0.55, amb=0.5)], mode=mode,
                          depth=0.3 if mode == "flicker" else 0.45, seed=sum(map(ord, name)) % 97)
    if name in FOG:
        q["fog"] = FOG[name]
    q.update(p)
    return q


def blank(ctx, t, d, **p):
    """Nothing but the theme backdrop."""


def with_badge(fn, year):
    def g(ctx, t, d, **p):
        fn(ctx, t, d, **p)
        R.badge(ctx, t, d, year)
    g.base = getattr(fn, "base", fn)
    g.__name__ = getattr(fn, "__name__", "scene")
    return g


# ---------------- the cut ----------------
def build(tl):
    beats = tl["beats"]
    total = tl["total"]
    st = {b["id"]: b["start"] for b in beats}
    order = [b["id"] for b in beats]
    T = []
    cnt = {"stmt": 0}
    SHORT = []

    def span(k):
        i = order.index(k)
        return st[k], (st[order[i + 1]] if i + 1 < len(order) else total)

    def P(fn, **p):
        return (fn, p)

    def IL(name, move="in", fallback=None, **p):
        name = SUBS.get(name, name)
        if _have(name):
            return (S.illus, il_params(name, move, **p))
        return (S.statement, dict(line=fallback or p.get("statement") or p.get("kicker") or name, color=S.GREY))

    def ST(line, color=None, v=0):
        return (E.statement_v, dict(v=v, line=line, color=color or S.INK))

    def L(k, *shots):
        """Use as many of the given shots as the beat needs (each <= 5 s, the first ones first)."""
        if k not in st:
            return
        a, b = span(k)
        n = max(1, math.ceil((b - a) / 4.98 - 1e-6))
        if n > len(shots):
            SHORT.append(f"{k}:{b - a:.1f}s/{len(shots)}")
            n = len(shots)
        edges = [a + (b - a) * i / n for i in range(n + 1)]
        for (fn, p), x0, x1 in zip(shots[:n], edges, edges[1:]):
            T.append((x0, x1, fn, p))

    def C(k, n, title):
        L(k, P(M.chapter, n=n, title=title, v=n))

    # ---------------- COLD OPEN ----------------
    T.append((0.0, st["t1"], blank, {}))
    L("t1", IL("t1_statements_mailroom", "in", kicker="1 DECEMBER 2008 · MIDTOWN MANHATTAN"),
        IL("t1b_envelope_slot", "in"), IL("t2b_stacked_statements", "in"))
    L("t2", P(M.statement_stack, source="[S3]"), IL("t2_statement_closeup", "in"))
    L("t3", P(M.photo_card, v=0, kicker="10 DECEMBER 2008", line="He told his sons.", source="[S1]"),
        IL("t3_office_corridor_night", "in"))
    L("t4", ST("So where did $65 billion go?", S.AMBER, v=0))
    L("t5", IL("t5_burning_paper_dark", "in", statement="Most of it never existed."), ST("Most of it never existed.", v=1))
    L("t6", IL("t6_ledger_open", "in", kicker="THE MONEY THAT DID EXIST"), ST("Most of it has been found.", S.AMBER, v=2))
    L("c0", P(M.title_ep))

    # ---------------- 1 · THE MACHINE ----------------
    C("c1", 1, "THE MACHINE")
    L("a1", IL("a1_trading_floor_2000s", "in", kicker="FORMER NASDAQ CHAIRMAN", source="[S2]"),
        P(M.photo_card, v=1, kicker="BERNARD L. MADOFF", line="Not a stranger on Wall Street.", source="[S2]"))
    L("a2", P(M.two_sides, source="[S2]"), IL("a2_trading_desk_real", "in"))
    L("a3", IL("a3_closed_door_17th", "in", statement="That side was the secret."))
    L("a3b", ST("Individuals. Charities. Pension funds.", v=2),
        IL("a3c_offshore_office", "in", kicker="FROM ALL OVER THE WORLD", source="[S3]"))
    L("a3c", P(M.feeder_tree, source="[S3] [S13]"), IL("a4_wire_transfer_desk", "in", statement="Feeder funds."))
    L("a4", P(M.statement_sheet, v=0, source="[S3]"), IL("a9_printer_paper", "in"))
    L("a5", P(M.smooth_line, source="[S6]"), IL("a5_steady_chart_paper", "in"))
    L("a6", P(M.statement_sheet, v=2, fake=True, start=2_480_000, end=2_492_300, source="[S4]"))
    L("a7", P(M.ponzi_loop, source="[S3] [S4]"), IL("a7_cash_in_out", "in"))
    L("a8", P(E.explainer_v, v=0, name="A PONZI SCHEME", lines=[(0.3, "Pays old clients"), (1.1, "with new clients' money")]),
        IL("a6_empty_server_room", "in", statement="Until the new money stops."))
    L("a8b", P(M.hundred_dollars), ST("Ten of it is the next person's money.", S.GREY, v=1))
    L("a8c", ST("Paid out of the next person's hundred.", S.INK, v=3), ST("That is the whole trick.", S.AMBER, v=2))
    L("a8d", IL("b6_inbox_tray", "in", statement="Nobody notices the hole."), ST("Nobody notices the hole.", S.AMBER, v=4))
    L("a9", P(M.statement_sheet, v=1, start=5_200_000, end=5_270_000, note="Profit never earned.", source="[S3]"),
        ST("Trades that never happened.", S.RED, v=1))
    L("a10", ST("$65 billion. On paper.", S.AMBER, v=5))

    # ---------------- 2 · THE WARNINGS ----------------
    C("c2", 2, "THE WARNINGS")
    L("b1", IL("b1_calculator_night", "in", kicker="SOME PEOPLE DID THE MATHS"), ST("They didn't like the answer.", v=6))
    L("b2", IL("b2_boston_window", "in", kicker="HARRY MARKOPOLOS · FRAUD INVESTIGATOR", source="[S6]"))
    L("b3", ST("He went to the SEC. More than once.", v=1))
    L("b3b", P(M.three_versions, source="[S6]"), ST("2000. 2001. 2005.", S.AMBER, v=2))
    L("b4", IL("b5_memo_desk", "in", statement="Only the third led to an investigation."), ST("Set aside. Twice.", S.RED, v=7))
    L("b5", P(E.quote_v, v=0, quote="The World's Largest Hedge Fund Is a Fraud", who="MARKOPOLOS · COMPLAINT TITLE",
              source="[S6]"),
        ST("The title said it plainly.", S.AMBER, v=3))
    L("b6", P(M.sec_tally, source="[S6]"), ST("Six warnings in sixteen years.", S.AMBER, v=2))
    L("b7", IL("b8_hearing_room", "in", kicker="3 EXAMINATIONS · 2 INVESTIGATIONS", source="[S6]"))
    L("b8", P(E.quote_v, v=1, quote="A thorough and competent investigation or examination was never performed.",
              who="SEC · OFFICE OF INSPECTOR GENERAL · 2009", source="[S6]"), ST("Never performed.", S.RED, v=1))
    L("b9", IL("b9_magnifier_docs", "left", statement="They never checked where the trades were."),
        ST("Caught in lies. Never checked.", v=8))
    L("b10", IL("b10_phone_on_desk", "in", kicker="ONE CALL TO A THIRD PARTY", source="[S6]"),
        ST("Would have shown there were none.", S.AMBER, v=9))
    L("b11", ST("One more number nobody lined up.", S.GREY, v=10))
    L("b12", P(M.gap_bars, source="[S1] [S2] [S3]"), P(N.count_up, v=4, value=17.1, prefix="$", suffix="B",
              caption="TOLD TO THE SEC · JANUARY 2008", source="[S1]"),
        ST("Almost four times as much on paper.", S.RED, v=11))

    # ---------------- 3 · THE RUN ----------------
    C("c3", 3, "THE RUN")
    L("d1", IL("d1_crisis_screens", "in", kicker="LATE 2008"), ST("A financial crisis.", v=12))
    L("d2", IL("d2_crowd_bank", "in", statement="All at once."), IL("d3_phones_ringing", "in"))
    L("d3", P(M.run_meter, source="[S1]"))
    L("d4", IL("d4_empty_safe", "in", statement="The new money had stopped."), ST("Nothing like that in the account.", v=13))
    L("d5", IL("d5_boardroom_night", "in", kicker="10 DECEMBER 2008", source="[S1]"))
    L("d6", P(E.quote_v, v=2, quote="It's all just one big lie.", who="MADOFF · PER THE FBI COMPLAINT", source="[S1]"),
        IL("d6_window_city_night", "in"))
    L("d7", IL("d7_apartment_door_morning", "in", kicker="11 DECEMBER 2008 · MORNING", source="[S1]"),
        IL("d8_fbi_car_street", "in"))
    L("d8", P(E.quote_v, v=3, quote="There is no innocent explanation.", who="MADOFF · TO AN FBI AGENT", source="[S1]"),
        P(M.photo_card, v=2, source="[S1]"))
    L("d9", IL("d9_courtroom_empty", "in", kicker="12 MARCH 2009 · GUILTY PLEA", statement="Eleven federal crimes."))
    L("d10", P(M.sentence_card, source="[S4]"), IL("d10_gavel", "in"))

    # ---------------- 4 · WHERE IT WENT ----------------
    C("c4", 4, "WHERE IT WENT")
    L("e1", ST("Where did the $65 billion go?", S.INK, v=14))
    L("e2", IL("e2_paper_fortune", "left", statement="Fake profit, printed on paper."), ST("Most of it was never there.", v=15))
    L("e3", P(M.paper_vs_cash, source="[S10]"), IL("e3_real_cash_small", "left"))
    L("e4", ST("It didn't vanish. It moved.", S.AMBER, v=16))
    L("e5", IL("e5_money_flowing", "in", kicker="PAID OUT TO EARLIER CLIENTS", source="[S10]"),
        ST("Withdrawals. Returns. Profit.", v=2))
    L("e6", IL("e6_beach_mansion", "in", statement="More out than in."))
    L("e6b", IL("e6b_scales_justice", "in", statement="Which number should count?"))
    L("e6c", P(M.two_numbers, v=0, source="[S12]"), IL("e17_kitchen_letter", "in"))
    L("e6d", P(M.two_numbers, v=1, pick_at=0.4, source="[S12]"))
    L("e6e", P(M.ruling_card, source="[S12]"),
        ST("They lost.", S.RED, v=2))
    L("e6f", P(E.quote_v, v=4, quote="Fictitious and arbitrarily assigned paper profits.", who="U.S. COURT OF APPEALS · 2011",
               source="[S12]"), ST("Paper profit is not money owed.", v=18))
    L("e6g", P(M.winners_losers, source="[S12]"), ST("Net losers. Net winners.", S.AMBER, v=19))
    L("e7", IL("e7_trustee_office", "in", kicker="TRUSTEE · IRVING PICARD", source="[S10]"),
        ST("He went after that money.", S.AMBER, v=3))
    L("e8", IL("e8_lawsuit_boxes", "in", kicker="BANKS · FEEDER FUNDS · NET WINNERS", source="[S10]"),
        ST("Paid with other people's money.", v=20))
    L("e9", IL("e9_palm_beach_estate", "in", kicker="THE BIGGEST SINGLE PAYMENT", source="[S7]"),
        ST("The Picower estate.", S.AMBER, v=21))
    L("e9b", P(E.explainer_v, v=1, name="JEFFRY PICOWER", lines=[(0.3, "Died in 2009"), (1.2, "Took billions out"),
                                                                   (2.2, "Said he never knew")], source="[S7]"),
        IL("e10_cheque_signing", "in"))
    L("e10", P(N.count_up, v=1, value=7.2, prefix="$", suffix="B", caption="RETURNED BY THE PICOWER ESTATE · 2010",
               source="[S7] [S8]"), IL("e14_counting_room", "in", statement="Every penny he received."))
    L("e11", P(E.big_number_v, v=0, value=7.2, prefix="$", suffix="B", decimals=1,
               caption="LARGEST FORFEITURE IN U.S. HISTORY · AT THE TIME", source="[S7]"))
    L("e12", IL("e12_bank_lobby", "in", kicker="JPMORGAN CHASE · MADOFF'S MAIN ACCOUNT", source="[S9]"))
    L("e13", P(M.dpa_card, source="[S9]"), ST("$1.7 billion.", S.AMBER, v=22))
    L("e13b", P(N.count_up, v=0, value=543, prefix="$", suffix="M", caption="PAID TO THE TRUSTEE ON TOP", source="[S9]"))
    L("e14", P(M.recovery_bars, v=0, rows=[("PICOWER ESTATE", 7.2, "a"), ("JPMORGAN · $1.7B + $543M", 2.243, "i"),
                                      ("TRUSTEE · ALL RECOVERIES", 15.4, "a")], title="RECOVERED OR AGREED · EARLY 2026",
               source="[S7] [S9] [S10]"), ST("About $15.4 billion so far.", S.AMBER, v=2))
    L("e14d", P(M.payout_rounds, source="[S10]"), ST("Paid out in rounds.", v=1),
        ST("Claims up to $1.8M: paid in full.", S.AMBER, v=3))
    L("e14e", ST("Larger claims: about 73%.", S.AMBER, v=24), ST("Plus an advance of up to $500,000.", v=1))
    L("e14f", P(E.explainer_v, v=2, name="SIPC", lines=[(0.3, "Pays the cost of the liquidation"),
                                                       (1.3, "Not taken from the victims")], source="[S10]"),
        ST("Paid by SIPC. Not by the victims.", S.AMBER, v=2))
    L("e14b", ST("Only direct clients of the firm could be paid.", v=3))
    L("e14c", P(M.claims_split, source="[S13]"), ST("Feeder-fund investors were turned down.", S.RED, v=25))
    L("e15", ST("A separate fund, for the victims the trustee couldn't reach.", v=1),
        P(N.count_up, v=3, value=4.3, prefix="$", suffix="B+", caption="PAID OUT BY THE FUND", source="[S11]"))
    L("e16", P(M.world_dots, source="[S11]"))
    L("e17", ST("Most lost less than $500,000.", v=26))
    L("e17b", P(N.count_up, v=2, value=2.2, prefix="$", suffix="B", caption="OF THE FUND · FROM THE PICOWER ESTATE",
                source="[S11]"), ST("The same estate, again.", S.AMBER, v=1))
    L("e18", P(M.recovery_bars, v=1, rows=[("TRUSTEE · PAID TO CLIENTS", 15.4, "a"), ("DOJ VICTIM FUND", 4.3, "i")],
               total="ABOUT $19 BILLION RETURNED", title="BOTH PROGRAMMES", source="[S10] [S11]"))
    L("e19", P(E.big_number_v, v=1, value=94, prefix="", suffix="%", decimals=0,
               caption="OF DOJ VICTIMS' LOSSES · COVERED", source="[S11]"),
        ST("About ninety-four per cent.", v=1))

    # ---------------- 5 · THE PAPER ----------------
    C("c5", 5, "THE PAPER")
    L("f1", P(E.quote_v, v=5, quote="No Ponzi scheme recovery in history comes close.", who="PER THE TRUSTEE",
              source="[S10]"), IL("e16_world_map_lights", "in"))
    L("f2", IL("f8_hands_return", "left", statement="Hiding in plain sight."))
    L("f3", IL("f3_empty_chair_window", "in", statement="Not everyone was made whole."),
        ST("None of that comes back.", S.GREY, v=27))
    L("f4", IL("f4_prison_corridor", "in", kicker="14 APRIL 2021 · DIED IN PRISON · AGED 82", source="[S5]"))
    L("f5", ST("The recovery is still running.", v=2),
        ST("Payments are still going out.", S.AMBER, v=1))
    L("c6", P(E.status_board, title="STATUS AS OF 29 DECEMBER 2026",
              rows=[("TRUSTEE · RECOVERED", "~$15.4 billion"), ("DOJ FUND · PAID", "$4.3 billion"),
                    ("DOJ VICTIMS · COVERED", "~94% of losses")], source="[S10] [S11]"))
    L("f6", ST("So where did the $65 billion go?", S.AMBER, v=29))
    L("f7", P(M.ink_finale, line="Only ever ink.", source="[S3]"))
    L("f8", IL("f7_ink_bottle", "in", statement="Passed from hand to hand."), ST("And taken back.", S.AMBER, v=30))
    end_at = st["f9"]
    T.append((end_at, total, S.end_card, {}))

    if SHORT:
        raise SystemExit("beats need more shots: " + " ".join(SHORT))
    T.sort(key=lambda x: x[0])
    T[:] = _fill_gaps(T, total)
    check_unique(T)
    check_no_flash(T, total)
    check_max_scene(T, total)
    return T, total


def _fill_gaps(T, total):
    out = []
    for i, (a, b, fn, p) in enumerate(T):
        if i + 1 < len(T):
            na = T[i + 1][0]
            if b < na - 0.02 and na - b < 1.5:
                b = na
            elif b > na:
                b = na
        out.append((a, b, fn, p))
    return [x for x in out if x[1] - x[0] > 0.02]


def check_unique(T):
    T0 = [(a, b, getattr(fn, "base", fn), p) for a, b, fn, p in T]
    free = (S.statement, E.statement_v, blank, S.illus)
    designs = [(fn.__name__, p.get("v"), p.get("mode")) for a, b, fn, p in T0 if fn not in free]
    dd = sorted({d for d in designs if designs.count(d) > 1}, key=str)
    names = [p["name"] for a, b, fn, p in T0 if fn is S.illus]
    dn = sorted({n for n in names if names.count(n) > 1})
    lines = [p["line"] for a, b, fn, p in T0 if fn is E.statement_v]
    dl = sorted({n for n in lines if lines.count(n) > 1 and n.strip()})
    if dd or dn or dl:
        raise SystemExit(f"REPEAT: designs {dd} pictures {dn} lines {dl}")


def check_no_flash(T, total):
    bad = [(round(a, 2), round(b, 2), getattr(fn, "__name__", "?")) for a, b, fn, p in T
           if b - a < 1.0 and fn is not blank]
    if bad:
        raise SystemExit(f"FLASH: scenes shorter than 1 s at {bad}")
    for (a1, b1, f1, _), (a2, b2, f2, _) in zip(T, T[1:]):
        if a2 < b1 - 0.05:
            raise SystemExit(f"OVERLAP: {getattr(f1, '__name__', '?')} {a1:.2f}-{b1:.2f} / {a2:.2f}")
        if a2 - b1 > 0.05:
            raise SystemExit(f"GAP: {b1:.2f}-{a2:.2f}")


def check_max_scene(T, total):
    bad = [(round(a, 2), round(b, 2), getattr(fn, "__name__", "?")) for a, b, fn, p in T
           if b - a > MAX_SHOT + 1e-3 and fn is not S.end_card]
    if bad:
        raise SystemExit(f"TOO LONG (> {MAX_SHOT} s): {bad}")
    if T[0][0] > 0.05 or T[-1][1] < total - 0.05:
        raise SystemExit("timeline does not cover the whole episode")


def main():
    args = sys.argv[1:]
    tl = json.load(open(args[0]))
    T, total = build(tl)
    if "--list" in args:
        for a, b, fn, p in T:
            print(f"{a:7.2f} {b:7.2f} {b - a:4.1f}  {getattr(fn, '__name__', '?'):16s} "
                  f"{p.get('name') or p.get('line') or p.get('title') or p.get('kind') or ''}")
        print(len(T), "shots ·", f"{total:.1f}s")
        return
    if "--still" in args:
        i = args.index("--still")
        for k in range(i + 1, len(args), 2):
            if args[k].startswith("--"):
                break
            engine.still(T, float(args[k]), args[k + 1])
            print("still", args[k], args[k + 1])
        return
    frames = None
    if "--from" in args:
        a = float(args[args.index("--from") + 1])
        b = float(args[args.index("--to") + 1])
        frames = range(int(a * engine.FPS), int(min(b, total) * engine.FPS))
    audio = None if args[1] == "none" else args[1]
    engine.render(T, total, args[2], audio=audio, frames=frames)
    print("wrote", args[2])


if __name__ == "__main__":
    main()
