import os
from pathlib import Path

ENTRY = "HargaPas. Sold to: Photographers, bakers, printers and small studios. Price: $9 per quote.\nThe page: HargaPas / Send us the request, get a ready-to-send price quote on one page. / Client message: “Hi Mira, can we use 4 of your bakery photos on Instagram and our website…\nThe Visitor, 74 out of 100: I looked for who stands behind HargaPas, and found only Mira, in the client's message. Name who checks the quote twice.\nThe page now: HargaPas / Send us the request, get a ready-to-send price quote on one page. / Behind HargaPas: Lux 16, the founder, checks every quote twice before it goes out, with price quote writers Buffy 2, Kaimen Tie Studio and Anang Record Desk on the team. / Client message: “Hi Mira, can we use 4 of your bakery photos on Instagram and our website for one year? What would that cost?” / Your rates: Instagram $25 per photo per year, website $50.…\nThe Visitor, 83 out of 100, it stays: Lux 16 checks it twice, and the table is real. The team names read like filler, though."

def main():
    assert 1 <= len(ENTRY) <= 1000
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

# Day 2 entry; updated with the latest stamped text, Day 3 follows.
