# 🧩 Power of Thor - Episode 1 (Niveau : Facile)

* **Lien CodinGame :** [Lien vers le puzzle](https://www.codingame.com/ide/puzzle/power-of-thor-episode-1)
* **Notions NSI mobilisées :**
  * *Types de base et transtypage (`int`, `str`),*
  * *Affectation multiple, Découpage en listes (`.split()`),*
  * *Boucle non bornée (`while`),*
  * *Structures conditionnelles (`if / elif`),*
  * *Concaténation de chaînes (`+=`),*
  * *Repérage dans un plan 2D.*

---

## 1. Spécification et Modélisation des données

* **Entrées (Initialisation) :** 
  * `lumiere_x`: l'abscisse de la lumière
  * `lumiere_y`: l'ordonnée de la lumière
  * `thor_x`: l'abscisse de Thor
  * `thor_y`: l'ordonnée de Thor
* **Entrées (Chaque tour) :**
  * `tours_restants`: Le nombre de tours restants pendant lesquels Thor peut se déplacer
* **Sortie (Postconditions) :** 
  * Affiche une des 8 directions possibles *("N","S","E","W","NE","NW","SE","SW")* afin de se diriger vers ou atteindre la lumière.

---

## 2. Analyse de la Complexité

* **Complexité temporelle par tour :** O(1) (temps constant)
  * *Justification :* Le nombre d'instructions exécutées à chaque itération de la boucle while True est strictement fixe, quelles que soient les coordonnées de Thor ou de l'éclair.
* **Complexité temporelle sur la partie complète :** O(1) (constante, au maximum 39 tours.)
* **Complexité spatiale (mémoire) :** O(1) (espace constant, seulement 5 variables stockées).

---

## 3. Pseudo-code et Trace d'exécution

### Pseudo-code
```text
DÉBUT
    Lire lumiere_x, lumiere_y, thor_x, thor_y

    // Boucle de jeu infinie
    TANT QUE Vrai FAIRE
        Lire tours_restants
        deplacement <- ""

        // Déplacement vertical (Nord / Sud)
        SI lumiere_y < thor_y ALORS
            deplacement <- deplacement + "N"
            thor_y <- thor_y - 1
        SINON SI lumiere_y > thor_y ALORS
            deplacement <- deplacement + "S"
            thor_y <- thor_y + 1
        FIN SI

        // Déplacement horizontal (Ouest / Est)
        SI lumiere_x < thor_x ALORS
            deplacement <- deplacement + "W"
            thor_x <- thor_x - 1
        SINON SI lumiere_x > thor_x ALORS
            deplacement <- deplacement + "E"
            thor_x <- thor_x + 1
        FIN SI

        Afficher deplacement
    FIN TANT QUE
FIN

```
*(Thor évolue sur une carte de 40 cases de large et 18 cases de hauteur. Attention, dans cet exercice, la case la plus en bas à droite est "X=39,Y=17")*

*Entrées initiales :* Lumière en `(5, 2)` et Thor en `(7, 4)` — *Entrées Tour 1 :* `10` tours restants — *Entrées Tour 2 :* `9` tours restants

*(Simulation réalisée avec la logique horizontale corrigée pour un déplacement cohérent vers la cible.)*

| Tour de boucle | `lumiere_y < thor_y` | `lumiere_x < thor_x` | Nouvelles coordonnées (`thor_x`, `thor_y`) | Sortie affichée (`deplacement`) |
| :--- | :---: | :---: | :---: | :---: |
| **Tour 1** | **Vrai** (`2 < 4`) | **Vrai** (`5 < 7`) | `(6, 3)` | `"NW"` |
| **Tour 2** | **Vrai** (`2 < 3`) | **Vrai** (`5 < 6`) | `(5, 2)` | `"NW"` |

---

## 4. Preuves formelles

* **Terminaison :** 
  * *Explication :* Du point de vue du moteur de jeu, soit V la distance de Chebyshev (nombre de cases restant à parcourir en diagonale ou ligne droite) entre Thor et la lumière, définie par V = max(|lumiere_x - thor_x|, |lumiere_y - thor_y|). V est un entier naturel qui décroît strictement de 1 à chaque tour (avec une mise à jour cohérente des coordonnées, Thor se rapproche d'une case sur au moins un axe à chaque étape). La partie s'arrête donc obligatoirement quand V = 0 (Thor atteint l'éclair et le serveur CodinGame interrompt alors la boucle `while True` du programme), ou au plus tard lorsque le compteur `tours_restants` atteint 0.
