# Analyse et aide à la décision sur les liaisons aériennes

## Objectif
Ce projet étudie les performances de liaisons aériennes et met en œuvre des méthodes
statistiques et décisionnelles classiques :

- régression linéaire simple par la méthode des moindres carrés
- corrélation de Pearson
- comparaison de périodes
- score multicritère pondéré pour classer les liaisons

## Jeu de données
Le fichier `data/route_performance.csv` contient 400 observations : une ligne par
liaison et année. Les variables utilisées sont l'année, la liaison, les aéroports,
la distance, la région, les compagnies, les passagers annuels, le prix moyen,
la fréquence hebdomadaire estimée et le revenu annuel

## Problématiques et méthodes

### 1 La distance est-elle associée au prix moyen ?
- Corrélation de Pearson
- Régression linéaire : `prix = a × distance + b`
- Évaluation : R2, MAE et RMSE sur un jeu de test séparé par liaison
- Simulation : saisie d'une distance pour obtenir une estimation

La relation est associative et ne démontre pas une causalité. Le prix dépend
également de l'année, de la région, de la concurrence et d'autres facteurs

### 2. La fréquence des vols est-elle liée au nombre de passagers ?
- Corrélation de Pearson
- Régression linéaire entre fréquence hebdomadaire et passagers annuels
- Affichage de l'équation et des indicateurs R2, MAE et RMSE

La capacité des avions n'est pas disponible : on ne peut donc pas calculer le taux de remplissage. La régression est descriptive et ne prouve pas qu'ajouter des vols provoque une hausse de la demande

### 3. Quelles liaisons ont le plus souffert de la crise et récupéré ?
Les mêmes liaisons sont comparées sur trois périodes : pré-Covid (2015-2019),
crise (2020-2021) et reprise/projection (2022-2026). Les variations en
pourcentage sont calculées pour les passagers et les revenus

Les années 2025 et 2026 doivent être qualifiées avant toute conclusion. Les moyennes de période ne prouvent pas à elles seules que la crise est l'unique cause des variations

### 4. Quelles liaisons prioriser ?
Un score multicritère est construit à partir des moyennes par liaison :

```py
score = 0,5 × score_passagers_normalisé + 0,5 × score_revenus_normalisé
```

Chaque composante est normalisée entre 0 et 100. Le classement peut être modifié en changeant le poids des passagers dans `route_priority_score`

Ce score représente une priorité selon les critères retenus


## Installation et exécution

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.main
```

## Tests
Depuis la racine :
```bash
python -m unittest discover -s tests -v
```

## Limites observées
- Les coûts, capacités des avions, taux de remplissage et caractéristiques détaillées
  des billets ne sont pas disponibles.
- Les projections doivent être distinguées des observations réelles.
- Les modèles linéaires simples ne contrôlent pas tous les facteurs confondants.
- Le score de priorité dépend des poids choisis ; il s'agit d'une aide à l'analyse,
  pas d'une décision automatique.

## Reproductibilité
Les séparations apprentissage/test utilisent une graine fixe (`random_state=42`).
Les données nettoyées sont exportées dans `data/route_performance_clean.csv`.
