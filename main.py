"""Entry writer for the gold-or-bitcoin bounty.
Second pass: explicit flush kept before close."""
import os

TEXT = "Bitcoin, not gold: a year from now, scarce digital money that moves in minutes beats a shiny rock that needs a vault, a guard, and a forklift."

os.makedirs("/output", exist_ok=True)
f = open("/output/entry.txt", "w", encoding="utf-8")
f.write(TEXT)
f.flush()
f.close()
