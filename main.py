import os
from pathlib import Path

ENTRY = 'HargaPas. Sold to: Photographers, bakers, printers and small studios. Price: $9 per quote.\nThe page: HargaPas / Send us the request, get a ready-to-send price quote on one page. / For photographers, bakers, printers and small studios who lose sales while they do…\nThe Visitor, 74 out of 100: I see the quote, not the request it answers. Put one client message above the table, so I see what goes in.\nThe page now: HargaPas / Send us the request, get a ready-to-send price quote on one page. / Client message: “Hi Mira, can we use 4 of your bakery photos on Instagram and our website for one year? What would that cost?” / Your rates: Instagram $25 per photo per year, website $50. HargaPas returns: / Use | Calculation | Fee / Instagram, 1 year | 4 x $25 | $100 / Website, 1 year | 4 x $50 | $200 / Total: $300 · Valid until 2027-01-12 / For…\nThe Visitor, 89 out of 100, it stays: The client message is there now, and the table answers it line by line. Stay, I can see what I would send.'

def main():
    assert 1 <= len(ENTRY) <= 1000
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

# Day 1 entry; updated with the latest stamped text on the following days.
