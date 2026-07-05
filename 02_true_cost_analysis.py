"""
02 — True Cost of Ownership Analysis
Miami-Dade County

Reveals the gap between listed/estimated costs and
actual true cost of ownership for Florida properties.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

np.random.seed(42)

NAVY  = "#1A2332"
GOLD  = "#C9A247"
GREEN = "#059669"
RED   = "#DC2626"
GRAY  = "#6B7280"

plt.rcParams.update({
    "figure.facecolor": "#FAF8F3",
    "axes.facecolor": "#FAF8F3",
    "axes.spines.top": False,
    "axes.spines.right": False,
})


# ── GENERATE SAMPLE PROPERTIES ────────────────────────────────────────────────
n = 500
home_values = np.random.uniform(350_000, 2_500_000, n)

# Mortgage payment (30yr, 7.2% rate, 20% down)
down_payment = home_values * 0.20
loan_amount = home_values * 0.80
monthly_rate = 0.072 / 12
n_payments = 360
mortgage = loan_amount * (monthly_rate * (1 + monthly_rate)**n_payments) / ((1 + monthly_rate)**n_payments - 1)

# Zillow-estimated monthly (mortgage + basic estimate)
zillow_estimate = mortgage + home_values * 0.001  # 0.1% for taxes/insurance rough est

# True costs
property_tax = home_values * 0.019 / 12          # ~1.9% effective rate in Miami-Dade
flood_insurance = np.random.uniform(3400, 7800, n) / 12
hurricane_insurance = np.random.uniform(4200, 9600, n) / 12
hoa = np.random.choice([0, 0, 150, 350, 650, 1200], n)
utilities = np.random.uniform(220, 480, n)
maintenance = home_values * 0.01 / 12            # 1% annual maintenance rule

true_total = mortgage + property_tax + flood_insurance + hurricane_insurance + hoa + utilities + maintenance

df = pd.DataFrame({
    "home_value": home_values,
    "zillow_estimate": zillow_estimate,
    "true_total": true_total,
    "gap": true_total - zillow_estimate,
    "gap_pct": (true_total - zillow_estimate) / zillow_estimate * 100,
    "mortgage": mortgage,
    "property_tax": property_tax,
    "flood_insurance": flood_insurance,
    "hurricane_insurance": hurricane_insurance,
    "hoa": hoa,
    "utilities": utilities,
    "maintenance": maintenance,
})

print(f"Average Zillow estimate:  ${df['zillow_estimate'].mean():>8,.0f}/mo")
print(f"Average true total:       ${df['true_total'].mean():>8,.0f}/mo")
print(f"Average monthly gap:      ${df['gap'].mean():>8,.0f}/mo")
print(f"Average annual gap:       ${df['gap'].mean()*12:>8,.0f}/yr")


# ── CHART 1: Cost breakdown stacked bar ───────────────────────────────────────
categories = ["$350K–$500K", "$500K–$750K", "$750K–$1M", "$1M–$1.5M", "$1.5M+"]
bins = [350_000, 500_000, 750_000, 1_000_000, 1_500_000, 3_000_000]
df["price_range"] = pd.cut(df["home_value"], bins=bins, labels=categories)

grouped = df.groupby("price_range")[
    ["mortgage", "property_tax", "flood_insurance",
     "hurricane_insurance", "hoa", "utilities", "maintenance"]
].mean()

fig, ax = plt.subplots(figsize=(13, 7))
colors = [NAVY, "#2D4A6B", RED, "#F87171", GOLD, GRAY, GREEN]
labels = ["Mortgage", "Property Tax", "Flood Insurance",
          "Hurricane Insurance", "HOA", "Utilities", "Maintenance"]

bottom = np.zeros(len(grouped))
for col, color, label in zip(grouped.columns, colors, labels):
    ax.bar(grouped.index, grouped[col], bottom=bottom,
           label=label, color=color, alpha=0.88, width=0.6)
    bottom += grouped[col].values

ax.set_title("True Monthly Cost of Ownership by Home Value — Miami-Dade",
             fontsize=14, fontweight="bold", color=NAVY, pad=15)
ax.set_xlabel("Home Price Range", color=GRAY)
ax.set_ylabel("Monthly Cost ($)", color=GRAY)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.legend(loc="upper left", fontsize=10)
plt.tight_layout()
plt.savefig("outputs/02_cost_breakdown.png", dpi=150, bbox_inches="tight")
plt.show()
print("✓ Chart 1: Cost breakdown by price range")


# ── CHART 2: Zillow vs Reality ────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 6))
ax.scatter(df["home_value"] / 1000, df["zillow_estimate"],
           alpha=0.4, color=GRAY, s=20, label="Zillow Estimate")
ax.scatter(df["home_value"] / 1000, df["true_total"],
           alpha=0.4, color=RED, s=20, label="True Total Cost")
ax.set_title("Zillow Estimate vs. True Monthly Cost — Miami-Dade",
             fontsize=14, fontweight="bold", color=NAVY, pad=15)
ax.set_xlabel("Home Value ($K)", color=GRAY)
ax.set_ylabel("Monthly Cost ($)", color=GRAY)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}K"))
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
ax.legend(fontsize=11)
plt.tight_layout()
plt.savefig("outputs/02_zillow_vs_reality.png", dpi=150, bbox_inches="tight")
plt.show()
print("✓ Chart 2: Zillow vs reality scatter")

print(f"\nKey insight: For a $750K Miami-Dade home, the average buyer")
print(f"underestimates their monthly cost by ${df[df['home_value'].between(700_000,800_000)]['gap'].mean():,.0f}/mo")
print(f"= ${df[df['home_value'].between(700_000,800_000)]['gap'].mean()*12:,.0f}/yr in hidden costs")
