"""Problématique 1 : la distance permet-elle d'estimer le prix moyen ?"""
import matplotlib.pyplot as plt
import numpy as np
import numpy as np
from src.data import load_data
from src.models import pearson_correlation, fit_linear_regression, regression_metrics

def main():
    data = load_data()

    # Séparation par liaison pour éviter qu'une même route soit à la fois
    # dans l'apprentissage et le test.
    routes = np.array(sorted(data["route"].unique()))
    rng = np.random.default_rng(42)
    rng.shuffle(routes)
    n_test = max(1, int(round(len(routes) * 0.25)))
    test_routes = set(routes[:n_test])
    test_mask = data["route"].isin(test_routes)
    train, test = data.loc[~test_mask], data.loc[test_mask]
    model = fit_linear_regression(train["distance_km"], train["avg_fare_usd"])
    slope, intercept = model["slope"], model["intercept"]
    predictions = slope * test["distance_km"].to_numpy() + intercept
    metrics = regression_metrics(test["avg_fare_usd"], predictions)
    corr = pearson_correlation(train["distance_km"], train["avg_fare_usd"])

    print("\n=== PROBLÉMATIQUE 1 : DISTANCE / PRIX ===")
    print(f"Équation estimée : prix = {slope:.5f} × distance + {intercept:.2f}")
    print(f"Corrélation de Pearson (apprentissage) : {corr:.3f}")
    print(f"Évaluation sur les liaisons test : R2={metrics['r2']:.3f}, "f"MAE={metrics['mae']:.2f} USD, RMSE={metrics['rmse']:.2f} USD")
    
    distance = float(input("Saisir une distance en km pour estimer un prix (ou Entrée pour ignorer) : ") or 0)
    
    if distance > 0:
        print(f"Prix estimé pour {distance:.0f} km : {slope * distance + intercept:.2f} USD")

    x_line = np.linspace(data["distance_km"].min(), data["distance_km"].max(), 100)
    plt.figure(figsize=(9, 6))
    plt.scatter(train["distance_km"], train["avg_fare_usd"], label="Apprentissage", alpha=.65)
    plt.scatter(test["distance_km"], test["avg_fare_usd"], label="Test", alpha=.65)
    plt.plot(x_line, slope*x_line+intercept, color="red", label="Régression linéaire")
    plt.xlabel("Distance (km)"); plt.ylabel("Prix moyen (USD)")
    plt.title("Estimation du prix moyen selon la distance"); plt.legend(); plt.grid(alpha=.3)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
