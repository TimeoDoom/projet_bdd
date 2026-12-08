"""Méthodes statistiques et décisionnelles"""
import numpy as np
import pandas as pd

def pearson_correlation(x, y):
    """Corrélation de Pearson calculée avec pandas"""
    result = pd.Series(x).corr(pd.Series(y))
    return float(result) if pd.notna(result) else float("nan")

def fit_linear_regression(x, y):
    """
    Ajuste une régression linéaire simple par moindres carrés ordinaires
    Retourne pente, intercept et prédictions sur les données fournies
    """
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)

    mask = np.isfinite(x) & np.isfinite(y)
    x, y = x[mask], y[mask]

    if len(x) < 3:
        raise ValueError("Il faut au moins trois observations valides")
    if np.unique(x).size < 2:
        raise ValueError("La variable explicative doit varier")
    
    slope, intercept = np.polyfit(x, y, 1)
    predictions = slope * x + intercept

    return {"slope": float(slope), "intercept": float(intercept),
            "predictions": predictions, "x": x, "y": y}

def regression_metrics(y_true, y_pred):
    """Calcule R2, MAE et RMSE"""
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)

    if len(y_true) == 0 or len(y_true) != len(y_pred):
        raise ValueError("Les séries réelles et prédites doivent être non vides et de même taille")
    
    errors = y_true - y_pred
    ss_total = np.sum((y_true - np.mean(y_true)) ** 2)
    r2 = 1 - np.sum(errors ** 2) / ss_total if ss_total > 0 else float("nan")

    return {"r2": float(r2), "mae": float(np.mean(np.abs(errors))), "rmse": float(np.sqrt(np.mean(errors ** 2)))}

def minmax_score(series):
    """Normalise une série entre 0 et 100  constante -> 50 pour tous"""
    values = pd.to_numeric(series, errors="coerce")
    low, high = values.min(), values.max()

    if pd.isna(low) or pd.isna(high):
        raise ValueError("Impossible de normaliser une série vide")
    if high == low:
        return pd.Series(50.0, index=values.index)
    
    return (values - low) / (high - low) * 100

def route_priority_score(data, passenger_weight=0.5):
    """
    Score décisionnel pondéré (0-100) sur passagers et revenus moyens par liaison
    Ce score n'est pas une mesure de rentabilité
    """
    if not 0 <= passenger_weight <= 1:
        raise ValueError("Le poids doit être compris entre 0 et 1")
    
    by_route = data.groupby("route", as_index=True)[
        ["annual_passengers_m", "annual_revenue_usd_m"]
    ].mean()
    by_route["score_passagers"] = minmax_score(by_route["annual_passengers_m"])
    by_route["score_revenus"] = minmax_score(by_route["annual_revenue_usd_m"])
    by_route["score_priorite"] = (
        passenger_weight * by_route["score_passagers"]
        + (1 - passenger_weight) * by_route["score_revenus"]
    )

    return by_route.sort_values("score_priorite", ascending=False)
