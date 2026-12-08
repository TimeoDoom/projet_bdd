"""Chargement, validation et préparation du jeu de données"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "data" / "route_performance.csv"
CLEAN_PATH = ROOT / "data" / "route_performance_clean.csv"

REQUIRED_COLUMNS = [
    "year", "route", "origin_iata", "destination_iata", "distance_km",
    "region", "main_airlines", "annual_passengers_m", "avg_fare_usd",
    "weekly_frequency_est", "annual_revenue_usd_m",
]
NUMERIC_COLUMNS = [
    "year", "distance_km", "annual_passengers_m", "avg_fare_usd",
    "weekly_frequency_est", "annual_revenue_usd_m",
]

def load_data(path=RAW_PATH):
    """Charge le CSV, nettoie les noms/chaînes et vérifie les colonnes"""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Fichier de données introuvable : {path}")
    try:
        df = pd.read_csv(path, skipinitialspace=True)
    except Exception as exc:
        raise ValueError(f"Impossible de lire le CSV {path}: {exc}") from exc

    df.columns = df.columns.str.strip()
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype("string").str.strip()

    missing = sorted(set(REQUIRED_COLUMNS) - set(df.columns))
    if missing:
        raise ValueError(f"Colonnes manquantes dans le CSV : {', '.join(missing)}")

    for col in NUMERIC_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    before = len(df)
    df = df.dropna(subset=NUMERIC_COLUMNS + ["route", "region"]).copy()
    if df.empty:
        raise ValueError("Aucune ligne exploitable après nettoyage.")
    if (df["distance_km"] <= 0).any():
        raise ValueError("La distance doit être strictement positive.")
    if (df["weekly_frequency_est"] < 0).any():
        raise ValueError("La fréquence hebdomadaire ne peut pas être négative.")
    if (df["annual_passengers_m"] < 0).any() or (df["annual_revenue_usd_m"] < 0).any():
        raise ValueError("Passagers et revenus ne peuvent pas être négatifs.")

    df["nb_compagnies"] = df["main_airlines"].fillna("").apply(
        lambda value: len([x for x in value.split(",") if x.strip()])
    )

    # Revenu en millions USD / nombre estimé de vols annuels.
    # Résultat conservé en millions USD par vol.
    annual_flights = df["weekly_frequency_est"] * 52
    df["revenu_par_vol_usd"] = (
        df["annual_revenue_usd_m"] * 1_000_000
        / annual_flights.replace(0, pd.NA)
    )

    df["periode"] = pd.cut(
        df["year"],
        bins=[2014, 2019, 2021, 2026],
        labels=["Pré-Covid (2015-2019)", "Crise Covid (2020-2021)",
                "Reprise / Projection (2022-2026)"],
        include_lowest=True,
    )
    df.attrs["lignes_supprimees"] = before - len(df)
    
    return df

def save_clean_data(df, path=CLEAN_PATH):
    """Exporte les données préparées"""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
