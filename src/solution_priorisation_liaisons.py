"""Problématique 4 : classer les liaisons selon un score multicritère"""
import matplotlib.pyplot as plt
from src.data import load_data
from src.models import route_priority_score

def main():
    data = load_data()
    score = route_priority_score(data, passenger_weight=0.5)

    print("\n=== PROBLÉMATIQUE 4 : PRIORISATION DES LIAISONS ===")
    print("Score = 50 % score passagers + 50 % score revenus (normalisés de 0 à 100)")
    print(score.head(10).round(2).to_string())
    print("\nLe score exprime une priorité selon deux critères choisis, pas la rentabilité.")

    top = score.head(10).sort_values("score_priorite")

    plt.figure(figsize=(9, 6))
    plt.barh(top.index, top["score_priorite"])
    plt.xlabel("Score de priorité (0-100)"); plt.ylabel("Liaison")
    plt.title("Top 10 des liaisons selon le score multicritère"); plt.grid(axis="x", alpha=.3)
    plt.tight_layout(); plt.show()

    by_region = data.groupby("region")["annual_revenue_usd_m"].mean().sort_values()
    by_region.plot.barh(figsize=(9, 6), title="Revenu annuel moyen par région", xlabel="Millions USD", ylabel="Région", grid=True)
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
