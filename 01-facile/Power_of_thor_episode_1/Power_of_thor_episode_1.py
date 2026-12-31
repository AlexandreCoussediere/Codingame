# lumière_x: l'abcisse de la lumière
# lumière_y: l'ordonée de la lumière
# thor_x: l'abcisse de Thor
# thor_y: l'ordonée de Thor

lumiere_x, lumiere_y, thor_x, thor_y = [int(i) for i in input().split()]

# boucle de jeu
while True:
    # Le nombre de tours restants pendant lesquels Thor peut se déplacer.
    tours_restants = int(input())
    deplacement = ""

    if lumiere_y < thor_y:
        deplacement += "N"
        thor_y -= 1
    elif lumiere_y > thor_y:
        deplacement += "S"
        thor_y += 1

    if lumiere_x < thor_x:
        deplacement += "W"
        thor_x -= 1
    elif lumiere_x > thor_x:
        deplacement += "E"
        thor_x += 1

    print(deplacement)
