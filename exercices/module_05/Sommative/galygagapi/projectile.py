import pygame
from settings import (
    COULEUR_LASER,
    COULEUR_LASER_ENNEMI,
    HAUTEUR,
    HAUTEUR_LASER,
    LARGEUR_LASER,
)

class Projectile(pygame.sprite.Sprite):

  def __init__(self, x, y, vitesse_y, est_ennemi=False):
    super().__init__()
    self.est_ennemi = est_ennemi
    couleur = COULEUR_LASER_ENNEMI if est_ennemi else COULEUR_LASER
    self.image = pygame.Surface(
        (LARGEUR_LASER, HAUTEUR_LASER), pygame.SRCALPHA
    )
    pygame.draw.rect(
        self.image,
        couleur,
        (0, 0, LARGEUR_LASER, HAUTEUR_LASER),
        border_radius=2,
    )
    self.rect = self.image.get_rect(centerx=x, centery=y)
    self.pos_y = float(self.rect.y)
    self.vitesse_y = vitesse_y

  def mettre_a_jour(self, dt):
    self.pos_y += self.vitesse_y * dt
    self.rect.y = int(self.pos_y)
    if self.rect.bottom < 0 or self.rect.top > HAUTEUR:
      self.kill()