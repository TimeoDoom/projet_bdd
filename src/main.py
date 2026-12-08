"""Point d'entrée : lancer une analyse ou l'ensemble des analyses"""
from src.data import load_data, save_clean_data
from src import analysis, solution_prix_distance, solution_frequence_passagers
from src import solution_crise_reprise, solution_priorisation_liaisons

def main():
    data = load_data()
    save_clean_data(data)
    
    print(f"Données chargées : {len(data)} lignes, {data['route'].nunique()} liaisons.")
    print("\n1. Analyse exploratoire\n2. Distance / prix\n3. Fréquence / passagers")
    print("4. Crise / reprise\n5. Priorisation\n6. Tout lancer\n0. Quitter")

    choice = input("Votre choix : ").strip()
    actions = {
        "1": analysis.main,
        "2": solution_prix_distance.main,
        "3": solution_frequence_passagers.main,
        "4": solution_crise_reprise.main,
        "5": solution_priorisation_liaisons.main,
    }

    if choice == "6":
        for action in actions.values(): action()
    elif choice in actions:
        actions[choice]()
    elif choice != "0":
        print("Choix invalide.")

if __name__ == "__main__":
    main()
