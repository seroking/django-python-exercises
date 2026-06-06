from django.shortcuts import render
from .generateur import lancer_des, test, simulation


def home(request):
    return render(request, "home.html")


def dice_simulation(request):
    experiences_10 = []
    tests_10 = []
    probabilites = []

    resultat = None
    nombre_choisi = 10
    pourcentage_choisi = None

    # 1. Afficher le résultat de 10 expériences
    for i in range(10):
        de1, de2 = lancer_des()

        experiences_10.append({
            "numero": i + 1,
            "de1": de1,
            "de2": de2
        })

        tests_10.append({
            "numero": i + 1,
            "de1": de1,
            "de2": de2,
            "egalite": test(de1, de2)
        })

    # Simulation personnalisée
    if request.method == "POST":
        nombre_choisi = int(request.POST.get("nombre_experiences", 10))
        resultat = round(simulation(nombre_choisi), 4)
        pourcentage_choisi = round(resultat * 100, 2)

    # 3. Calculer les probabilités demandées dans l'exercice
    valeurs = [1, 10, 20, 100, 1000, 5000, 10000, 100000]

    for n in valeurs:
        proba = simulation(n)

        probabilites.append({
            "n": n,
            "probabilite": round(proba, 4),
            "pourcentage": round(proba * 100, 2)
        })

    return render(request, "dice.html", {
        "experiences_10": experiences_10,
        "tests_10": tests_10,
        "probabilites": probabilites,
        "resultat": resultat,
        "nombre_choisi": nombre_choisi,
        "pourcentage_choisi": pourcentage_choisi,
    })

def exceptions_page(request):
    resultat = None
    erreur = None
    dividende = ""
    diviseur = ""

    if request.method == "POST":
        try:
            dividende = float(request.POST.get("dividende"))
            diviseur = float(request.POST.get("diviseur"))

            resultat_calcul = dividende / diviseur

        except ZeroDivisionError:
            erreur = "Erreur détectée : division par zéro impossible."

        except ValueError:
            erreur = "Erreur détectée : veuillez saisir des nombres valides."

        else:
            resultat = resultat_calcul

        finally:
            message_final = "Bloc finally exécuté : fin du traitement."

    else:
        message_final = None

    return render(request, "exceptions.html", {
        "resultat": resultat,
        "erreur": erreur,
        "dividende": dividende,
        "diviseur": diviseur,
        "message_final": message_final,
    })

class Animal:
    nb_animaux = 0

    def __init__(self, nom, age, espece):
        self.__nom = nom
        self.__age = age
        self.espece = espece
        Animal.nb_animaux += 1

    def get_nom(self):
        return self.__nom

    def get_age(self):
        return self.__age

    def parler(self):
        return f"{self.__nom} fait un son..."

    def afficher_informations(self):
        return f"Nom : {self.__nom}, Âge : {self.__age}, Espèce : {self.espece}"


class Chien(Animal):
    def __init__(self, nom, age, race):
        super().__init__(nom, age, "Chien")
        self.race = race

    def parler(self):
        return f"{self.get_nom()} aboie : Woof !"


class Chat(Animal):
    def __init__(self, nom, age, race):
        super().__init__(nom, age, "Chat")
        self.race = race

    def parler(self):
        return f"{self.get_nom()} miaule : Miaou !"


def poo_page(request):
    resultat = None
    animal_choisi = "chien"
    nom = "Rex"
    age = 3

    if request.method == "POST":
        animal_choisi = request.POST.get("animal")
        nom = request.POST.get("nom")
        age = int(request.POST.get("age"))

        if animal_choisi == "chien":
            animal = Chien(nom, age, "Berger")
        elif animal_choisi == "chat":
            animal = Chat(nom, age, "Siamois")
        else:
            animal = Animal(nom, age, "Animal général")

        resultat = {
            "type": animal.espece,
            "infos": animal.afficher_informations(),
            "parole": animal.parler()
        }

    demonstrations = [
        {
            "type": "Animal",
            "nom": "Animal simple",
            "resultat": Animal("Animal simple", 2, "Animal").parler()
        },
        {
            "type": "Chien",
            "nom": "Rex",
            "resultat": Chien("Rex", 4, "Berger").parler()
        },
        {
            "type": "Chat",
            "nom": "Mimi",
            "resultat": Chat("Mimi", 2, "Siamois").parler()
        }
    ]

    return render(request, "poo.html", {
        "resultat": resultat,
        "animal_choisi": animal_choisi,
        "nom": nom,
        "age": age,
        "demonstrations": demonstrations
    })