import random


def lancer_des():
    de1 = random.randint(1, 6)
    de2 = random.randint(1, 6)
    return de1, de2


def test(de1, de2):
    return de1 == de2


def simulation(n):
    nb_egalites = 0

    for i in range(n):
        de1, de2 = lancer_des()

        if test(de1, de2):
            nb_egalites += 1

    return nb_egalites / n