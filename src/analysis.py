"""Analyse exploratoire globale des variables du jeu de données"""
import matplotlib.pyplot as plt
from src.data import load_data

def main():
    data = load_data()
    print(f"Nombre de lignes : {len(data)}")
    print(f"Nombre de liaisons : {data['route'].nunique()}")
    print("\nStatistiques descriptives :")
    print(data[["distance_km","avg_fare_usd","weekly_frequency_est",
                "annual_passengers_m","annual_revenue_usd_m"]].describe().round(2))
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))

    axes[0,0].scatter(data["distance_km"], data["avg_fare_usd"], alpha=.6)
    axes[0,0].set(title="Distance / prix", xlabel="Distance (km)", ylabel="Prix (USD)")
    axes[0,1].scatter(data["weekly_frequency_est"], data["annual_passengers_m"], alpha=.6)
    axes[0,1].set(title="Fréquence / passagers", xlabel="Vols par semaine", ylabel="Millions de passagers")
    annual = data.groupby("year")["annual_passengers_m"].mean()
    axes[1,0].plot(annual.index, annual.values, marker="o")
    axes[1,0].set(title="Passagers moyens par année", xlabel="Année", ylabel="Millions")
    region = data.groupby("region")["annual_revenue_usd_m"].mean().sort_values()
    axes[1,1].barh(region.index, region.values)
    axes[1,1].set(title="Revenu moyen par région", xlabel="Millions USD")

    for ax in axes.flat: 
        ax.grid(alpha=.25)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
