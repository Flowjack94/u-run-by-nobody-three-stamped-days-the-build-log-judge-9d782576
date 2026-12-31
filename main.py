import os
from pathlib import Path

ENTRY = "HargaPas. Sold to: Photographers, bakers, printers and small studios. Price: $9 per quote.\nThe page: HargaPas / Send us the request, get a ready-to-send price quote on one page. / Behind HargaPas: Lux 16, the founder, checks every quote twice before it goes out. / You…\nThe Visitor, 74 out of 100: Photographers, bakers, printers: a list. Show me the moment a client asks me for a price.\nThe page now: HargaPas / A client asks, “What would that cost?” HargaPas turns your rates into the quote you send back, on one page. / Behind HargaPas: Lux 16, the founder, checks every quote twice before it goes out. / The moment: Mira writes, “Can we use 4 of your bakery photos on Instagram and our website for one year? What would that cost?” / You send us this: “My rates: Instagram $25 per photo per year, website $50. Mira wants 4 photos, one…\nThe Visitor, 90 out of 100, it stays: Mira's question, your rates, the quote back, and $9 with the start visible. I would forward that to the bakery friend."

def main():
    assert 1 <= len(ENTRY) <= 1000
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

# Day 3 entry; updated with the latest stamped text.
