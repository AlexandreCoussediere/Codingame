# 🧩 Onboarding (Niveau : Facile)

* **Lien CodinGame :** [Lien vers le puzzle](https://www.codingame.com/ide/puzzle/onboarding)
* **Notions NSI mobilisées :** *Types de base (`str`, `int`), Structures conditionnelles (`if / else`), Boucle non bornée (`while`)*

---

## 1. Spécification et Modélisation des données

* **Entrées (Préconditions, reçues à chaque tour de jeu) :** 
  * `ennemi_1` (`str`) : nom du premier ennemi.
  * `distance_1` (`int`) : distance du premier ennemi.
  * `ennemi_2` (`str`) : nom du second ennemi.
  * `distance_2` (`int`) : distance du second ennemi.
* **Sortie (Postconditions) :** 
  * Affiche une chaîne de caractères (`str`) correspondant au nom de l'ennemi le plus proche (`ennemi_1` ou `ennemi_2`).

---

## 2. Analyse de la Complexité

* **Complexité temporelle par tour :** O(1) (temps constant)
  * *Justification :* À chaque tour, l'algorithme effectue une unique comparaison entre deux entiers et un affichage, indépendamment du nombre total d'ennemis dans la partie.
* **Complexité temporelle sur la partie complète :** O(N) où N est le nombre de tours de jeu.
* **Complexité spatiale (mémoire) :** O(1) (espace constant, seulement 4 variables stockées).

---

## 3. Pseudo-code et Trace d'exécution

### Pseudo-code
```text
Tant que le jeu est en cours Faire
  Lire ennemi_1, distance_1, ennemi_2, distance_2
  Si distance_1 < distance_2 Alors
    Afficher ennemi_1
  Sinon
    Afficher ennemi_2
  Fin Si
Fin Tant que
```

### Trace d'exécution (simulation sur 2 tours)
*Entrées Tour 1 :* `("A", 100)` et `("B", 200)` — *Entrées Tour 2 (A est détruit, C apparaît) :* `("C", 300)` et `("B", 150)`

| Tour de boucle | `ennemi_1` (`dist`) | `ennemi_2` (`dist`) | `distance_1 < distance_2` | Sortie affichée |
| :--- | :---: | :---: | :---: | :---: |
| **Tour 1** | `"A"` (`100`) | `"B"` (`200`) | **Vrai** (`100 < 200`) | `"A"` |
| **Tour 2** | `"C"` (`300`) | `"B"` (`150`) | **Faux** (`300 < 150`) | `"B"` |

---

## 4. Preuves formelles

* **Terminaison :** 
  * *Explication :* Du point de vue du moteur de jeu, soit V le nombre d'ennemis restants. V est un entier naturel (V ≤ 0) qui décroît strictement de 1 à chaque tour (un ennemi est détruit par tour). La partie s'arrête donc obligatoirement quand V = 0 (le serveur CodinGame interrompt alors la boucle `while True` du programme).
