# Boucle du jeu
while 1:
    enemy_1 = input()  # nom de ennemi 1
    dist_1 = int(input())  # distance de enenmi 1
    enemy_2 = input()  # nom de ennemi 2
    dist_2 = int(input())  # distance de ennemi 2

    if dist_1 < dist_2:
        print(enemy_1)

    else:
        print(enemy_2)
