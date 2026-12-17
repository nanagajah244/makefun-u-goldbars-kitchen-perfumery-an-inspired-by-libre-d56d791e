import os

ENTRY = """Libre-Inspired Perfume — one 10.00 g bottle
Original inspired-by blend, not the proprietary formula.
Top: lavender oil 0.30 g, mandarin oil 0.30 g, blackcurrant absolute 0.10 g, petitgrain oil 0.20 g.
Heart: lavender oil 0.20 g, orange blossom absolute 0.30 g, jasmine absolute 0.20 g.
Base: musk accord 0.20 g, vanilla absolute 0.10 g, cedarwood oil 0.10 g, ambergris accord 0.10 g.
Carrier: perfumer's alcohol 7.90 g.
Mix: Weigh base, heart, then top into the bottle (0.01 g scale). Add alcohol, cap, shake 30 seconds.
Macerate: Rest 14 days dark and cool; shake gently daily in week one.
Safety: Patch-test on inner elbow, wait 24 hours; stop if irritated.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
