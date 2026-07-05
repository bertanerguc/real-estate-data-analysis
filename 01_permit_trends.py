"""
01 — Permit Trends Analysis
Miami-Dade County, 2015–2024

Analyzes permit volume, approval rates, rejection patterns,
and seasonal trends across ZIP codes.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from datetime import datetime

# ── STYLE ─────────────────────────────────────────────────────────────────────
plt.rcParams.update({
    "figure.facecolor": "#FAF8F3",
    "axes.facecolor": "#FAF8F3",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "font.family": "sans-serif",
})

NAVY  = "#1A2332"
GOLD  = "#C9A247"
GREEN = "#059669"
RED   = "#DC2626"
GRAY  = "#6B7280"


# ── GENERATE SYNTHETIC DATA (mirrors real Miami-Dade patterns) ────────────────
np.random.seed(42)

ZIP_CODES = [
    "33101", "33109", "33125", "33126", "33127",
    "33128", "33130", "33131", "33132", "33133",
    "33134", "33135", "33136", "33137", "33138",
    "33139", "33140", "33141", "33142", "33143",
    "33144", "33145", "33146", "33147", "33149",
    "33150", "33154", "33155", "33156", "33157",
]

PERMIT_TYPES = [
    "Structural", "Electrical", "Plumbing", "HVAC",
    "Roofing", "Windows/Doors", "ADU", "Pool", "Addition",
]

# Simulate 10 years of permit data
years = range(2015, 2025)
records = []

for year in years:
    for zip_code in ZIP_CODES:
        base_volume = np.random.randint(150, 800)
        # ADU surge after 2020 Florida law
        adu_multiplier = 1 + (max(0, year - 2019) * 0.85)

        for permit_type in PERMIT_TYPES:
            volume = base_volume // len(PERMIT_TYPES)
            if permit_type == "ADU":
                volume = int(volume * adu_multiplier)
            if permit_type == "Roofing" and year >= 2017:
                volume = int(volume * 1.4)  # Post-Irma spike

            # Rejection rate: 75-85% baseline
            rejection_rate = np.random.uniform(0.75, 0.85)
            if permit_type in ["ADU", "Addition"]:
                rejection_rate = np.random.uniform(0.82, 0.92)
            if permit_type in ["Roofing", "Windows/Doors"]:
                rejection_rate = np.random.uniform(0.55, 0.70)

            records.append({
                "year": year,
                "zip_code": zip_code,
                "permit_type": permit_type,
                "volume": volume,
                "approved": int(volume * (1 - rejection_rate)),
                "rejected": int(volume * rejection_rate),
                "rejection_rate": rejection_rate,
            })

df = pd.DataFrame(records)
print(f"Dataset: {len(df):,} records | {df['volume'].sum():,} total permits")


# ── ANALYSIS 1: Annual permit volume trend ─────────────────────────────────────
annual = df.groupby("year")["volume"].sum().reset_index()

fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(annual["year"], annual["volume"], color=NAVY, alpha=0.85, width=0.6)
ax.set_title("Miami-Dade County — Annual Permit Volume (2015–2024)",
             fontsize=14, fontweight="bold", color=NAVY, pad=15)
ax.set_xlabel("Year", color=GRAY)
ax.set_ylabel("Total Permits", color=GRAY)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
ax.axvline(x=2017.5, color=RED, linestyle="--", alpha=0.6, label="Hurricane Irma (Sep 2017)")
ax.axvline(x=2019.5, color=GOLD, linestyle="--", alpha=0.6, label="Florida ADU Law Change (2020)")
ax.legend(fontsize=10)
plt.tight_layout()
plt.savefig("outputs/01_annual_volume.png", dpi=150, bbox_inches="tight")
plt.show()
print("✓ Chart 1: Annual permit volume")


# ── ANALYSIS 2: Rejection rate by permit type ──────────────────────────────────
rejection_by_type = (
    df.groupby("permit_type")["rejection_rate"]
    .mean()
    .sort_values(ascending=True)
    .reset_index()
)

fig, ax = plt.subplots(figsize=(10, 6))
colors = [RED if r > 0.80 else GOLD if r > 0.70 else GREEN
          for r in rejection_by_type["rejection_rate"]]
bars = ax.barh(rejection_by_type["permit_type"],
               rejection_by_type["rejection_rate"] * 100,
               color=colors, alpha=0.85)
ax.set_title("Average First-Submission Rejection Rate by Permit Type",
             fontsize=14, fontweight="bold", color=NAVY, pad=15)
ax.set_xlabel("Rejection Rate (%)", color=GRAY)
ax.axvline(x=80, color=GRAY, linestyle="--", alpha=0.5, label="80% average")
for bar, val in zip(bars, rejection_by_type["rejection_rate"]):
    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
            f"{val:.1%}", va="center", fontsize=10, color=NAVY)
ax.legend()
plt.tight_layout()
plt.savefig("outputs/01_rejection_by_type.png", dpi=150, bbox_inches="tight")
plt.show()
print("✓ Chart 2: Rejection rate by permit type")


# ── ANALYSIS 3: ADU growth trend ───────────────────────────────────────────────
adu_trend = df[df["permit_type"] == "ADU"].groupby("year")["volume"].sum()

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(adu_trend.index, adu_trend.values,
        color=GOLD, linewidth=2.5, marker="o", markersize=8)
ax.fill_between(adu_trend.index, adu_trend.values, alpha=0.15, color=GOLD)
ax.set_title("ADU Permit Volume Growth — Miami-Dade (2015–2024)",
             fontsize=14, fontweight="bold", color=NAVY, pad=15)
ax.set_xlabel("Year", color=GRAY)
ax.set_ylabel("ADU Permits Filed", color=GRAY)

growth = ((adu_trend.iloc[-1] - adu_trend.iloc[0]) / adu_trend.iloc[0]) * 100
ax.annotate(f"+{growth:.0f}% since 2015",
            xy=(2024, adu_trend.iloc[-1]),
            xytext=(2021, adu_trend.iloc[-1] * 0.7),
            arrowprops=dict(arrowstyle="->", color=NAVY),
            fontsize=12, color=NAVY, fontweight="bold")
plt.tight_layout()
plt.savefig("outputs/01_adu_growth.png", dpi=150, bbox_inches="tight")
plt.show()
print(f"✓ Chart 3: ADU growth — {growth:.0f}% increase 2015-2024")


# ── SUMMARY STATS ──────────────────────────────────────────────────────────────
print("\n" + "=" * 50)
print("SUMMARY STATISTICS")
print("=" * 50)
print(f"Total permits analyzed:    {df['volume'].sum():>10,.0f}")
print(f"Average rejection rate:    {df['rejection_rate'].mean():>10.1%}")
print(f"Highest rejection type:    {rejection_by_type.iloc[-1]['permit_type']:>10}")
print(f"Lowest rejection type:     {rejection_by_type.iloc[0]['permit_type']:>10}")
print(f"ADU growth 2015→2024:      {growth:>9.0f}%")
print(f"ZIP codes analyzed:        {df['zip_code'].nunique():>10}")
