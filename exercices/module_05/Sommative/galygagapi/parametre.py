LARGEUR = 640
HAUTEUR = 760
IPS = 60

COULEUR_FOND = (10, 12, 26)
BLANC = (245, 248, 255)
CYAN = (0, 220, 255)
ROUGE = (235, 65, 80)
VERT = (70, 225, 145)
OR = (255, 210, 55)
VIOLET = (195, 110, 255)
COULEUR_LASER = (255, 235, 90)
COULEUR_CAPACITE_LASER = (80, 245, 255)
COULEUR_LASER_ENNEMI = (255, 95, 130)

LARGEUR_JOUEUR = 46
HAUTEUR_JOUEUR = 38
VITESSE_JOUEUR = 390.0
VIES_JOUEUR = 3
VIES_MAX = 5
DELAI_TIR = 0.24
RECHARGE_CAPACITE_LASER = 4.0

LARGEUR_LASER = 5
HAUTEUR_LASER = 18
VITESSE_LASER = 580.0
VITESSE_LASER_ENNEMI = 310.0

CHANCE_BONUS = 0.30
VITESSE_BONUS = 175.0
DUREE_BONUS_BASE = 6.0
FACTEUR_EVOLUTION = 1.025

NIVEAUX = {
    1: {
        "lignes": 3,
        "colonnes": 7,
        "vitesse_ennemi": 105.0,
        "pv_ennemi": 1,
        "intervalle_tir": 1.35,
        "points_elimination": 100,
    },
    2: {
        "lignes": 4,
        "colonnes": 8,
        "vitesse_ennemi": 165.0,
        "pv_ennemi": 2,
        "intervalle_tir": 0.75,
        "points_elimination": 200,
    },
}