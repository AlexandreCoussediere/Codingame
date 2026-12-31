# 🚀 CodinGame — Approche Algorithmique & Rigueur NSI

![Python](https://img.shields.io/badge/Python-14354C?style=for-the-badge&logo=python&logoColor=ffde57)

Bienvenue sur mon dépôt d'entraînement algorithmique sur la plateforme **[CodinGame](https://codingame.com)**. 

Actuellement élève de Seconde, j'ai créé ce projet avec un objectif précis : **ne pas me contenter de faire passer les tests, mais résoudre chaque puzzle avec la rigueur exigée au Baccalauréat de la spécialité NSI (Numérique et Sciences Informatiques).**

---

## 🎯 Objectifs et Méthodologie

Plutôt que de coder directement à l'instinct, chaque problème est traité selon une démarche scientifique en **deux étapes** :

### 1. La conception théorique sur papier (`README.md` de chaque puzzle)
Avant d'écrire la moindre ligne de Python, chaque puzzle fait l'objet d'une fiche d'analyse complète comprenant :
* **Spécification et modélisation :** Définition stricte des entrées (préconditions), des sorties (postconditions) et choix justifié des structures de données (`list`, `dict`, `set`, matrices...).
* **Analyse de la complexité :** Calcul de la complexité temporelle et spatiale en notation asymptotique (O(1), O(log(n)), O(n), O(n*log(n)), O(n²) en fonction des contraintes de taille de l'énoncé.
* **Pseudo-code et Trace d'exécution :** Rédaction de l'algorithme indépendant du langage et simulation à la main via un tableau d'état des variables.
* **Preuves formelles :** Démonstration de la **terminaison** (via un variant de boucle) et de la **correction** (via un invariant de boucle) pour les algorithmes itératifs non bornés (`while`) ou récursifs.

### 2. L'implémentation propre en Python (`solution.py`)
Le code respecte les conventions de la **PEP 8** et les attentes de l'épreuve pratique du bac NSI :
* **Découpage modulaire :** Séparation stricte entre la logique algorithmique (fonctions pures) et les entrées/sorties spécifiques à CodinGame (`input` / `print`).
* **Typage statique (Type Hinting) :** Annotation systématique des paramètres et des retours de fonctions (`def resoudre(donnees: list[int]) -> int:`).
* **Documentation :** Présence de *docstrings* détaillées pour chaque fonction.
* **Tests unitaires :** Vérification des cas nominaux et des cas limites à l'aide d'instructions `assert`.

---

## 📂 Architecture du dépôt

Les puzzles sont classés par niveau de difficulté croissant :

```text
codingame-nsi/
├── README.md                  # Présentation générale et sommaire
├── 01-facile/                 # Bases, boucles, conditions, tableaux 1D
│   └── onboarding/            # Exemple de dossier
│       ├── README.md          # Fiche de conception théorique
│       └── solution.py        # Implémentation Python documentée et testée
├── 02-moyen/                  # Dichotomie, dictionnaires, matrices 2D, parcours
└── 03-difficile/              # Graphes (BFS/DFS), programmation dynamique, gloutons
```

---

## 📊 Progression & Sommaire des Puzzles

### 🟢 Niveau Facile

| Puzzle | Compétences codingame | Complexité | Dossier |
| :--- | :--- | :---: | :---: |
| **Onboarding** | Conditions | O(1) par tour | [Voir la fiche](./01-facile/onboarding/) |
| **Power of Thor - Episode 1** | Conditions | O(1) sur la partie | [Voir la fiche](.01-facile/Power_of_thor_episode_1) |

### 🟡 Niveau Moyen

| Puzzle | Notions NSI mobilisées | Complexité | Dossier |
| :--- | :--- | :---: | :---: |
| *À venir* | - | - | - |

### 🔴 Niveau Difficile

| Puzzle | Notions NSI mobilisées | Complexité | Dossier |
| :--- | :--- | :---: | :---: |
| *À venir* | - | - | - |

---

## 🛠️ Outils utilisés
* **Langage :** Python 3 (100% bibliothèque standard)
* **Éditeur :** IDE de Codingame
* **Plateforme :** [CodinGame](https://codingame.com)
