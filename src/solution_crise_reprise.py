"""Problématique 3 : comparer les mêmes liaisons avant, pendant et après la crise"""
import matplotlib.pyplot as plt
import pandas as pd
from src.data import load_data

PRE = "Pré-Covid (2015-2019)"
CRISIS = "Crise Covid (2020-2021)"
RECOVERY = "Reprise / Projection (2022-2026)"

def compare_periods(data, metric):
    table = data.pivot_table(index="route", columns="periode", values=metric, aggfunc="mean", observed=False)
    table = table.reindex(columns=[PRE, CRISIS, RECOVERY]).dropna()
    if table.empty:
        raise ValueError(f"Pas assez de données comparables pour {metric}.")
    table["variation_crise_pct"] = (table[CRISIS]-table[PRE])/table[PRE]*100
    table["variation_reprise_pct"] = (table[RECOVERY]-table[PRE])/table[PRE]*100
    return table

def main():
    data = load_data()

    metrics = {"annual_passengers_m": "Passagers annuels (millions)",
               "annual_revenue_usd_m": "Revenu annuel (millions USD)"}
    
    results = {}

    print("\n=== PROBLÉMATIQUE 3 : CRISE / REPRISE ===")

    for col, label in metrics.items():
        table = compare_periods(data, col); results[col] = table
        print(f"\n{label} — {len(table)} liaisons comparables")
        print(f"Variation médiane pendant la crise : {table['variation_crise_pct'].median():.1f} %")
        print(f"Variation médiane reprise/projection vs pré-crise : {table['variation_reprise_pct'].median():.1f} %")
        print("\nPlus fortes baisses pendant la crise :")
        print(table.nsmallest(5, "variation_crise_pct")["variation_crise_pct"].round(1).to_string())

    passenger = results["annual_passengers_m"]
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    passenger.nsmallest(10, "variation_crise_pct")["variation_crise_pct"].sort_values().plot.barh(ax=axes[0])
    passenger.nlargest(10, "variation_reprise_pct")["variation_reprise_pct"].sort_values().plot.barh(ax=axes[1])
    axes[0].set_title("Plus fortes baisses pendant la crise"); axes[1].set_title("Plus fortes variations en reprise/projection")
   
    for ax in axes: 
        ax.set_xlabel("Variation (%)"); ax.grid(axis="x", alpha=.3)

    plt.tight_layout()
    plt.show()
    
    print("\nAttention : les données 2025-2026 doivent être vérifiées (observations réelles ou projections)")

if __name__ == "__main__":
    main()
