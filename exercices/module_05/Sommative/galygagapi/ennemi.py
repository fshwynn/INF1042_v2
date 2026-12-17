import pygame
from parametre import OR, ROUGE, VERT, VITESSE_LASER_ENNEMI
from projectile import Projectile


class Ennemi(pygame.sprite.Sprite):

    def __init__(
        self, x, y, vitesse_x, pv, points, vitesse_tir=VITESSE_LASER_ENNEMI
    ):
        super().__init__()
        self.largeur, self.hauteur = 36, 28
        self.pv, self.pv_max, self.points = pv, pv, points
        self.vitesse_x, self.direction = vitesse_x, 1
        self.vitesse_tir = vitesse_tir
        self.image = pygame.Surface(
            (self.largeur, self.hauteur), pygame.SRCALPHA
        )
        self._actualiser_apparence()
        self.rect = self.image.get_rect(topleft=(x, y))
        self.pos_x, self.pos_y = float(x), float(y)

    def _actualiser_apparence(self):
        self.image.fill((0, 0, 0, 0))
        couleur = (
            ROUGE if self.pv < self.pv_max else (OR if self.pv_max > 1 else VERT)
        )
        pygame.draw.rect(
            self.image,
            couleur,
            (2, 4, self.largeur - 4, self.hauteur - 8),
            border_radius=5,
        )
        for ox in (8, self.largeur - 14):
            pygame.draw.rect(self.image, (15, 18, 32), (ox, 10, 6, 5))

    def toucher(self, degats=1):
        self.pv -= degats
        if self.pv <= 0:
            self.kill()
            return True
        self._actualiser_apparence()
        return False

    def deplacer_horizontalement(self, dt):
        self.pos_x += self.vitesse_x * self.direction * dt
        self.rect.x = int(self.pos_x)

    def descendre(self, pas=22.0):
        self.direction *= -1
        self.pos_y += pas
        self.rect.y = int(self.pos_y)

    def tirer(self, projectiles_ennemis):
        projectiles_ennemis.add(
            Projectile(
                self.rect.centerx,
                self.rect.bottom + 4,
                self.vitesse_tir,
                est_ennemi=True,
            )
        )