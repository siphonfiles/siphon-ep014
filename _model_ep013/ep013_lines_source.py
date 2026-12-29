"""Ep. 013 — "Where Did Bernie Madoff's $65 Billion Actually Go?" Single source of truth for the script.

Writes:
  sound/ep013/ep013_vo.json      Thomas (narration, off screen) -> tts-lines.yml
  sound/ep013/ep013_beats.json   full order: vo + cards
  episodes/013-madoff.md         readable script
Facts: research/ep013-facts.md (S1-S11). Information date: 29 December 2026.
No presenter intro and no mention of AI in the video (rule from ep. 006); disclosure stays in the description.
"""
import json, os

B = []


def vo(i, text, src=None):
    B.append(dict(id=i, kind="vo", text=text, src=src))


def card(i, dur, text):
    B.append(dict(id=i, kind="card", dur=dur, text=text))


# ------------------------------------------------------------------ cold open
vo("t1", "On the first of December, 2008, about forty-eight hundred account statements went out from an office in Midtown Manhattan.", "S3")
vo("t2", "Added together, they said the clients owned sixty-four point eight billion dollars.", "S3")
vo("t3", "Ten days later, the man who signed them told his sons it was all one big lie.", "S1")
vo("t4", "So where did sixty-five billion dollars go?", None)
vo("t5", "The honest answer is stranger than any heist. Most of it never existed.", None)
vo("t6", "And the money that did exist? Most of it has been found. This is the story of where it went.", "S10, S11")
card("c0", 2.4, "WHERE DID THE $65 BILLION GO?")

# ------------------------------------------------------------------ act 1: the machine
card("c1", 1.8, "1 · THE MACHINE")
vo("a1", "Bernard Madoff was not a stranger on Wall Street. He had been chairman of the Nasdaq stock market.", "S2")
vo("a2", "His firm had two sides. One was a real trading business, run in the open.", "S2")
vo("a3", "The other managed money for private clients. And that side was the secret.", "S2, S3")
vo("a3b", "Over the years, money came from individuals, charities, trusts, pension funds and hedge funds. Some of them from all over the world.", "S3")
vo("a3c", "Many never met him. They were in funds that quietly passed their money on to Madoff. Wall Street called them feeder funds.", "S3, S13")
vo("a4", "Clients sent him cash. Every month, they got a statement showing trades, and profits.", "S3")
vo("a5", "Up markets, down markets, the gains kept coming. Small, steady, and remarkably smooth.", "S6")
vo("a6", "But according to his own guilty plea, there were no trades.", "S4")
vo("a7", "The money from new clients was simply used to pay the clients who wanted to cash out.", "S3, S4")
vo("a8", "That's a Ponzi scheme. It works for as long as new money comes in faster than old money leaves.", None)
vo("a8b", "Picture it with small numbers. You hand over a hundred dollars. A year later, your statement says a hundred and ten.", None)
vo("a8c", "If you ask for your money back, it's paid out of the next person's hundred.", None)
vo("a8d", "As long as most people leave their money in, nobody notices the hole.", None)
vo("a9", "And every statement made the paper fortune bigger. Profits that were never earned, on trades that never happened.", "S3")
vo("a10", "That's how sixty-five billion dollars appeared. On paper.", "S3")

# ------------------------------------------------------------------ act 2: the warnings
card("c2", 1.8, "2 · THE WARNINGS")
vo("b1", "The returns were so smooth that some people did the maths, and didn't like the answer.", "S6")
vo("b2", "One of them was a fraud investigator called Harry Markopolos.", "S6")
vo("b3", "He went to the Securities and Exchange Commission with his concerns. More than once.", "S6")
vo("b3b", "He sent his first warning in 2000. Then again in 2001. Then a longer version in 2005.", "S6")
vo("b4", "The first two versions of his complaint were set aside. Only the third led to an investigation.", "S6")
vo("b5", "Its title didn't leave much room for doubt. The World's Largest Hedge Fund Is a Fraud.", "S6")
vo("b6", "Between 1992 and 2008, the SEC received six substantive complaints about Madoff.", "S6")
vo("b7", "It ran three examinations and two investigations.", "S6")
vo("b8", "And its own inspector general later concluded that a thorough and competent investigation was never performed.", "S6")
vo("b9", "Investigators caught him in lies, the report says. But they never checked where the trades actually were.", "S6")
vo("b10", "A single check with an independent third party could have shown there were none, the report found.", "S6")
vo("b11", "And there was one more number nobody lined up.", None)
vo("b12", "In January 2008, his firm told the SEC it managed about seventeen billion dollars. That December, the statements added up to almost four times that.", "S1, S2, S3")

# ------------------------------------------------------------------ act 3: the run
card("c3", 1.8, "3 · THE RUN")
vo("d1", "What finally ended it wasn't a regulator. It was a financial crisis.", None)
vo("d2", "In late 2008, with markets collapsing, clients wanted their money back. All at once.", "S1")
vo("d3", "According to the FBI complaint, requests reached about seven billion dollars.", "S1")
vo("d4", "There was nothing like that in the account. The machine needed new money, and the new money had stopped.", "S1")
vo("d5", "On the tenth of December, he met senior people at his firm, including his sons.", "S1")
vo("d6", "He said he was finished. That it was all one big lie. Basically, a giant Ponzi scheme.", "S1")
vo("d7", "His sons went to the authorities. The next morning, FBI agents knocked on his door.", "S1")
vo("d8", "One of them asked if there was an innocent explanation. He said there was no innocent explanation.", "S1")
vo("d9", "In March 2009, he pleaded guilty to eleven federal crimes.", "S4")
vo("d10", "That June, the judge gave him one hundred and fifty years. The maximum.", "S4")

# ------------------------------------------------------------------ act 4: where it went
card("c4", 1.8, "4 · WHERE IT WENT")
vo("e1", "So, back to the question. Where did the sixty-five billion dollars go?", None)
vo("e2", "Start with the fact that most of it was never there. It was fake profit, printed on paper.", "S3")
vo("e3", "The real money, the cash people actually deposited, was much smaller. Roughly seventeen to twenty billion dollars.", "S10")
vo("e4", "And most of that real money didn't vanish either. It moved.", "S10")
vo("e5", "Over the decades, it was paid out to earlier clients. As withdrawals, as returns, as profit.", "S10")
vo("e6", "Some of them took out far more than they ever put in.", "S10")
vo("e6b", "Which raised a brutal question. When the firm collapsed, which number should count?", "S12")
vo("e6c", "The balance on a client's last statement? Or the cash they actually put in, minus what they took out?", "S12")
vo("e6d", "The trustee chose the cash. Fake profit, he argued, is not money anyone is owed.", "S12")
vo("e6e", "Clients who had spent years believing in their statements fought him in court. And in 2011, they lost.", "S12")
vo("e6f", "The appeals court said that paying out the statement balances would treat fictitious paper profits as real.", "S12")
vo("e6g", "That one ruling split the victims in two. Net losers, who had put in more than they ever got back. And net winners, who had taken out more.", "S12")
vo("e7", "So after the arrest, a court-appointed trustee, Irving Picard, went after that money.", "S10")
vo("e8", "He sued banks, feeder funds, and the net winners. The people who, often without knowing it, had been paid with other people's money.", "S10, S12")
vo("e9", "The biggest single payment came from the estate of one of Madoff's longest-standing clients, Jeffry Picower.", "S7")
vo("e9b", "Picower had died in 2009. Over the years, he had taken billions out of his Madoff accounts. He said he never knew about the fraud.", "S7")
vo("e10", "In 2010, his widow agreed to hand back seven point two billion dollars. Every penny he had received, according to the prosecutors.", "S7, S8")
vo("e11", "At the time, it was the largest forfeiture in American history.", "S7")
vo("e12", "Then came the bank. Madoff's main account was at JPMorgan Chase.", "S9")
vo("e13", "In 2014, the bank admitted failures in its anti-money laundering controls, and agreed to forfeit one point seven billion dollars.", "S9")
vo("e13b", "It paid the trustee another five hundred and forty-three million on top.", "S9")
vo("e14", "The trustee's total kept climbing. As of early 2026, he had recovered, or agreed to recover, about fifteen point four billion dollars.", "S10")
vo("e14d", "That money goes out in rounds. As of early 2026, every account with a claim of up to about one point eight million dollars has been paid in full.", "S10")
vo("e14e", "Larger accounts have received about seventy-three per cent of their claims, on top of an advance of up to five hundred thousand dollars.", "S10")
vo("e14f", "And the cost of running the liquidation isn't taken from the victims. It's paid by SIPC, the industry-funded body that protects brokerage customers.", "S10")
vo("e14b", "But the trustee could only pay people who had accounts directly with Madoff's firm.", "S13")
vo("e14c", "Of roughly sixteen thousand claims, about two thirds were turned down. They had invested through feeder funds and other vehicles, not directly.", "S13")
vo("e15", "So the Justice Department set up a separate fund, for victims the trustee couldn't reach. It paid out more than four point three billion dollars.", "S11")
vo("e16", "It went to forty thousand nine hundred and thirty victims in a hundred and twenty-seven countries.", "S11")
vo("e17", "Most of them had lost less than half a million dollars.", "S11")
vo("e17b", "About two point two billion of that fund came from the same place as before. The Picower estate.", "S11")
vo("e18", "Together, the two programmes have returned around nineteen billion dollars.", "S10, S11")
vo("e19", "For those Justice Department victims, that covered about ninety-four per cent of what they lost.", "S11")

# ------------------------------------------------------------------ act 5: the paper
card("c5", 1.8, "5 · THE PAPER")
vo("f1", "According to the trustee, no Ponzi scheme recovery in history comes close, in dollars or in share of the money recovered.", "S10")
vo("f2", "Here, it was hiding in plain sight. In the accounts of the people who had been paid with it.", "S10")
vo("f3", "But not everyone was made whole. Losses that were never filed, years of waiting, families broken apart. None of that comes back.", None)
vo("f4", "Bernard Madoff died in prison in April 2021. He was eighty-two.", "S5")
vo("f5", "The recovery is still running. As of the date this video was made, the trustee is still making payments.", "S10")
card("c6", 3.2, "STATUS AS OF 29 DECEMBER 2026\nTrustee: ~$15.4B recovered · DOJ fund: $4.3B paid · ~94% of DOJ victims' losses")
vo("f6", "So where did the sixty-five billion go?", None)
vo("f7", "Most of it was only ever ink, on forty-eight hundred statements.", "S3")
vo("f8", "The real money had been passed from hand to hand. And, one lawsuit at a time, it was taken back.", "S10, S11")
vo("f9", "This is Siphon Files. Every claim in this video is sourced in the description.", None)
card("c7", 3.0, "SOURCES IN THE DESCRIPTION")

if __name__ == "__main__":
    import sys
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs(f"{root}/sound/ep013", exist_ok=True)
    os.makedirs(f"{root}/episodes", exist_ok=True)
    json.dump([dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"],
              open(f"{root}/sound/ep013/ep013_vo.json", "w"), indent=1)
    json.dump(B, open(f"{root}/sound/ep013/ep013_beats.json", "w"), indent=1)
    v = [dict(id=b["id"], text=b["text"], seed=1) for b in B if b["kind"] == "vo"]
    n = (len(v) + 2) // 3
    for k in range(3):
        json.dump(v[k * n:(k + 1) * n], open(f"{root}/sound/ep013/ep013_vo_part{k + 1}.json", "w"), indent=1)
    words = sum(len(b["text"].split()) for b in B if b["kind"] == "vo")
    with open(f"{root}/episodes/013-madoff.md", "w") as f:
        f.write("# Ep. 013 — Where Did Bernie Madoff's $65 Billion Actually Go?\n\n")
        f.write(f"Script v2, {sum(1 for b in B if b['kind']=='vo')} lines, {words} words. Facts: research/ep013-facts.md.\n\n")
        for b in B:
            if b["kind"] == "card":
                f.write(f"\n**[CARD {b['dur']}s] {b['text']}**\n\n")
            else:
                f.write(f"- `{b['id']}` {b['text']}" + (f"  _[{b['src']}]_" if b.get("src") else "") + "\n")
    print("lines", sum(1 for b in B if b["kind"] == "vo"), "words", words)
