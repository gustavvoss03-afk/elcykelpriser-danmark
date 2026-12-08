"""Tegner medianprisen pr. dag fra prisindeks-daglig.csv.
Kun standardbibliotek kraeves; har du matplotlib, faar du en PNG (medianpris.png),
ellers skrives en tekstoversigt i terminalen.
Kald:  python3 eksempel.py
Data: Find Elcykel (findelcykel.dk/prisindeks/), CC BY 4.0
"""
import csv
from pathlib import Path

fil = Path(__file__).with_name("prisindeks-daglig.csv")
with open(fil, newline="", encoding="utf-8") as f:
    raekker = list(csv.DictReader(f))

def tal(v):
    return int(v) if v else None

datoer = [r["dato"] for r in raekker]
elc = [tal(r["median_elcykler_kr"]) for r in raekker]
lad = [tal(r["median_ladcykler_kr"]) for r in raekker]
kr = lambda n: f"{n:,}".replace(",", ".") + " kr." if n else "-"

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    print("matplotlib er ikke installeret - viser tekst i stedet.\n")
    print(f"{'dato':<12}{'elcykler':>14}{'el-ladcykler':>16}")
    for d, a, b in zip(datoer, elc, lad):
        print(f"{d:<12}{kr(a):>14}{kr(b):>16}")
else:
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(datoer, elc, label="Elcykler (uden ladcykler)")
    ax.plot(datoer, lad, label="El-ladcykler")
    ax.set_title("Medianpris pr. dag - Find Elcykel (CC BY 4.0)")
    ax.set_ylabel("kr.")
    ax.set_xticks(datoer[::5])
    ax.tick_params(axis="x", rotation=45)
    ax.legend()
    fig.tight_layout()
    fig.savefig(Path(__file__).with_name("medianpris.png"), dpi=120)
    print("Gemte medianpris.png")
