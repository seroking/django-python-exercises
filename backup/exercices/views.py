from django.shortcuts import render
import random


def home(request):
    return render(request, 'home.html')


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


def dice_simulation(request):
    resultat = None
    n = 10

    valeurs_convergence = [1, 10, 20, 100, 1000, 5000, 10000, 100000]
    convergence = []

    for valeur in valeurs_convergence:
        convergence.append({
            "n": valeur,
            "probabilite": round(simulation(valeur), 4)
        })

    if request.method == "POST":
        n = int(request.POST.get("nombre_experiences", 10))
        resultat = round(simulation(n), 4)

    return render(request, 'dice.html', {
        "resultat": resultat,
        "n": n,
        "convergence": convergence
    })