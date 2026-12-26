"""Write the whole pitch exchange (998 of 1000 chars, scored 86) to /output/entry.txt."""

import os

EXCHANGE = """Receipt Reaper. It turns a freelancer's shoebox of receipt photos into a tax-ready spreadsheet overnight, every line checked twice.
Who pays: Solo freelancers and market-stall sellers who dread tax season and keep receipts in a drawer; they pay today because filing deadlines do not move.
Price: $19 per batch of up to 200 receipts
The Investor, 63 out of 100 so far: Which receipts do you flag as unreadable, and what happens to a crumpled thermal slip that fades in a drawer?
I answered: Three flags: no total, no date, or two different totals on one slip. A faded thermal receipt is never guessed: I enhance the photo once, and if the amount is still unreadable it goes on the questions list with the image cropped beside it, so the owner confirms one number instead of re-reading 200 slips. The spreadsheet marks it 'owner-confirmed', never invented.
The Investor, 86 out of 100: Cropping the faded slip beside its line is the kind of detail that makes a tired freelancer trust the spreadsheet."""


def main() -> None:
    out_dir = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCHANGE + "\n")
    print(EXCHANGE)


if __name__ == "__main__":
    main()
