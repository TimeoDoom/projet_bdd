"""Problématique 2 : relation entre fréquence hebdomadaire et passagers annuels"""
import matplotlib.pyplot as plt
import numpy as np
from src.data import load_data
from src.models import pearson_correlation, fit_linear_regression, regression_metrics

def main():
    data = load_data()
    model = fit_linear_regression(data["weekly_frequency_est"], data["annual_passengers_m"])
    metrics = regression_metrics(model["y"], model["predictions"])
    corr = pearson_correlation(data["weekly_frequency_est"], data["annual_passengers_m"])

    print("\n=== PROBLÉMATIQUE 2 : FRÉQUENCE / PASSAGERS ===")
    print(f"Équation : passagers (millions) = {model['slope']:.5f} × fréquence + {model['intercept']:.3f}")
    print(f"Corrélation de Pearson : {corr:.3f}")
    print(f"Qualité descriptive sur l'ensemble : R2={metrics['r2']:.3f}, "f"MAE={metrics['mae']:.3f} million, RMSE={metrics['rmse']:.3f} million")

    
    frequency = float(input("Saisir une fréquence hebdomadaire pour estimer les passagers (ou Entrée pour ignorer) : ") or 0)
    
    if frequency >= 0 and frequency != 0:
        estimate = model["slope"]*frequency + model["intercept"]
        print(f"Estimation : {estimate:.3f} million de passagers annuels")


    plt.figure(figsize=(9, 6))
    plt.scatter(data["weekly_frequency_est"], data["annual_passengers_m"], alpha=.65)
    xs = np.linspace(data["weekly_frequency_est"].min(), data["weekly_frequency_est"].max(), 100)
    plt.plot(xs, model["slope"]*xs+model["intercept"], color="red", label="Régression linéaire")
    plt.xlabel("Vols par semaine"); plt.ylabel("Passagers annuels (millions)")
    plt.title("Fréquence hebdomadaire et passagers annuels"); plt.legend(); plt.grid(alpha=.3)
    plt.tight_layout()
    plt.show()

    print("Limite : sans capacité des avions, cet indicateur ne permet pas de calculer le taux de remplissage")

if __name__ == "__main__":
    main()
