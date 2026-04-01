from turtle import *
from random import*

# ========================= Le rectangle des batîments ====================================

def rectangle_colore(x, y, longueur, largeur, remplissage, contour):
    pencolor(contour)
    fillcolor(remplissage)
    up()
    goto(x, y)
    down()
    begin_fill()
    for i in range(2):
        forward(largeur)
        left(90)
        forward(longueur)
        left(90)
    end_fill()

def carre_colore(x, y, longueur, remplissage, contour):
    rectangle_colore(x, y, longueur, longueur, remplissage, contour)

# ========================= Les fenêtres ====================================

def fenetre(x_fenetre, y_fenetre):
    carre_colore(x_fenetre, y_fenetre, 20, "grey", "black")

# ========================= Regroupement des fonctions pour créer les bâtiments ====================================

def batiment(x, y, longueur, largeur, remplissage, contour):    
    rectangle_colore(x, y, longueur, largeur, remplissage, contour)
    rectangle_colore(x + largeur // 2 - 30 // 2, y, 60, 30, "brown", "black")
    y_fenetre = y + 40
    while y_fenetre < y + longueur - 60:
        x_fenetre = x + 10
        y_fenetre = y_fenetre + 30
        while x_fenetre < x + largeur - 20:
            fenetre(x_fenetre, y_fenetre)
            x_fenetre = x_fenetre + 30

# ========================= Génération de la Lune ====================================

def lune(x, y, remplissage, contour):
    pencolor(contour)
    fillcolor(remplissage)
    up()
    goto(x, y)
    down()
    begin_fill()
    circle(50)
    end_fill()

# ========================= Le regroupement des fonctions afin de créer le paysage entier aléatoirement ====================================

def paysage():
    x = -315
    y = -235
    longueur = 435
    largeur = 600
    remplissage = "black"
    contour = "black"
    rectangle_colore(x, y, longueur, largeur, remplissage, contour)
    lune(80, 90, "white", "black")
    lune(110, 90, "black", "black")
    rectangle_colore(x, y, longueur - 420, largeur, "grey", "grey")
    x_batiment = x + 10
    y_batiment = y + 15
    while x_batiment < x + largeur - 70:
        aleatoire=randint(1, 5)
        if aleatoire == 1 :
            couleur = "blue"
        elif aleatoire == 2 :
            couleur = "pink"
        elif aleatoire == 3 :
            couleur = "green"
        elif aleatoire == 4 :
            couleur = "yellow"
        elif aleatoire == 5 :
            couleur = "red"
        largeur_bat = randint(70, 110)
        batiment(x_batiment, y_batiment, randint(210, 350), largeur_bat, couleur, "black")
        x_batiment = x_batiment + largeur_bat + 1
speed(0)
paysage()
done()
    