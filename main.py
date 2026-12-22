import random
import time


MAINS = {
    "pierre": r"""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""",
    "feuille": r"""
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
""",
    "ciseaux": r"""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""",
}

LARGEUR = 24 
nom_joueur = input("Salut, comment je t'appelle?\n")

def miroir(ligne):
    """Retourne une ligne horizontalement pour que la main regarde à gauche."""
    return ligne.ljust(LARGEUR)[::-1].translate(str.maketrans("()", ")("))


def afficher_mains(choix_ordi, choix_joueur):
    gauche = MAINS[choix_ordi].strip("\n").split("\n")
    droite = MAINS[choix_joueur].strip("\n").split("\n")
    print(f"\n{'ORDINATEUR':<{LARGEUR}}    {nom_joueur:>{LARGEUR}}")
    for g, d in zip(gauche, droite):
        print(f"{g:<{LARGEUR}}      {miroir(d)}")
    print()

#def effacer_ecran():
#   print("\033[2J\033[H", end="")

#def secouer():
#    for mot in ["Pierre...", "Feuille...", "Ciseaux !"]:
#        for decalage in (0, 2):   # 0 = poings en haut, 2 = en bas
#            effacer_ecran()
#            print("\n" * decalage, end="")
#            afficher_mains("pierre", "pierre")
#            print(mot)
#            time.sleep(0.25)


print("\nJouons à pierre, feuille, ciseaux !")
time.sleep(1.5)

choix_possibles = ["pierre", "feuille", "ciseaux"]
victoires_joueur = 0
victoires_ordi = 0

while victoires_joueur < 2 and victoires_ordi < 2:
    choix_joueur = input("\nChoisis entre pierre, feuille et ciseaux :\n ").strip().lower()
    if choix_joueur not in choix_possibles:
        print("\nCe n'est pas l'un des choix que je t'ai proposé🤨.")
      
        continue

    choix_ordi = random.choice(choix_possibles)
#    secouer()
#    effacer_ecran()
    afficher_mains(choix_ordi, choix_joueur)
    time.sleep(2)
  
    print(f"L'ordinateur a choisi : {choix_ordi}")
    time.sleep(1.5)

    if choix_joueur == choix_ordi:
        print("\nÉgalité")
        time.sleep(0.8)
      
    elif (choix_joueur, choix_ordi) in [("pierre", "ciseaux"), ("ciseaux", "feuille"), ("feuille", "pierre")]:
        victoires_joueur += 1
        print("\nTu gagnes la manche")
        time.sleep(0.8)
    else:
        victoires_ordi += 1
        print("\nL'ordinateur gagne la manche")
        time.sleep(0.8)

    print(f"\n{nom_joueur} : {victoires_joueur}, Ordinateur : {victoires_ordi}.")
    time.sleep(0.8)
  

if victoires_joueur > victoires_ordi:
    print(f"\nFélicitations {nom_joueur} ! Tu as gagné la partie.🥳🥳")
else:
    print("\nL'ordinateur t'a battu 😂✌🏾")
    time.sleep(3)

time.sleep(10)
print("\nPartie terminée, à bientôt. !")