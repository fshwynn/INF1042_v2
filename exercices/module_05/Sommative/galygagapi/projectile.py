import random
import pygame
from parametre import (
    COULEUR_CAPACITE_LASER,
    COULEUR_LASER,
    COULEUR_LASER_ENNEMI,
    CYAN,
    HAUTEUR,
    HAUTEUR_LASER,
    LARGEUR_LASER,
    OR,
    VIOLET,
    VITESSE_BONUS,
)


class Projectile(pygame.sprite.Sprite):

    def __init__(
        self,
        x,
        y,
        vitesse_y,
        est_ennemi=False,
        vitesse_x=0.0,
        degats=1,
        transpercant=False,
    ):
        super().__init__()
        self.degats = degats
        self.transpercant = transpercant
        self.ennemis_touches = set()

        if est_ennemi:
            couleur = COULEUR_LASER_ENNEMI
            largeur, hauteur = LARGEUR_LASER, HAUTEUR_LASER
        elif transpercant:
            couleur = COULEUR_CAPACITE_LASER
            largeur, hauteur = LARGEUR_LASER + 7, HAUTEUR_LASER + 28
        else:
            couleur = COULEUR_LASER
            largeur, hauteur = LARGEUR_LASER, HAUTEUR_LASER

        self.image = pygame.Surface((largeur, hauteur), pygame.SRCALPHA)
        pygame.draw.rect(
            self.image,
            couleur,
            (0, 0, largeur, hauteur),
            border_radius=2,
        )
        self.rect = self.image.get_rect(centerx=x, centery=y)
        self.pos_x = float(self.rect.x)
        self.pos_y = float(self.rect.y)
        self.vitesse_x = vitesse_x
        self.vitesse_y = vitesse_y

    def mettre_a_jour(self, dt):
        self.pos_x += self.vitesse_x * dt
        self.pos_y += self.vitesse_y * dt
        self.rect.x = int(self.pos_x)
        self.rect.y = int(self.pos_y)
        if self.rect.bottom < 0 or self.rect.top > HAUTEUR:
            self.kill()


class Bonus(pygame.sprite.Sprite):

    def __init__(self, x, y, multiplicateur=1.0):
        super().__init__()
        self.type_bonus = random.choice(["TIR_RAPIDE", "VIE", "TIR_MULTIPLE"])
        self.multiplicateur = multiplicateur
        self.image = pygame.Surface((26, 26), pygame.SRCALPHA)
        if self.type_bonus == "TIR_RAPIDE":
            couleur = OR
        elif self.type_bonus == "VIE":
            couleur = CYAN
        else:
            couleur = VIOLET

        pygame.draw.circle(self.image, couleur, (13, 13), 12)
        pygame.draw.circle(self.image, (15, 18, 32), (13, 13), 8)
        pygame.draw.circle(self.image, couleur, (13, 13), 4)

        self.rect = self.image.get_rect(center=(x, y))
        self.pos_y = float(self.rect.y)
        self.vitesse_y = VITESSE_BONUS * multiplicateur

    def mettre_a_jour(self, dt):
        self.pos_y += self.vitesse_y * dt
        self.rect.y = int(self.pos_y)
        if self.rect.top > HAUTEUR:
            self.kill()