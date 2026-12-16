import pygame
from exercices.module_05.Sommative.galygagapi.projectile import Projectile
from settings import OR, ROUGE, VERT, VITESSE_LASER_ENNEMI

class Ennemi(pygame.sprite.Sprite):

  def __init__(self, x, y, vitesse_x, pv, points):
    super().__init__()
    self.largeur = 36
    self.hauteur = 28
    self.pv = pv
    self.pv_max = pv
    self.points = points
    self.vitesse_x = vitesse_x
    self.direction = 1

    self.image = pygame.Surface((self.largeur, self.hauteur), pygame.SRCALPHA)
    self._actualiser_apparence()

    self.rect = self.image.get_rect(topleft=(x, y))
    self.pos_x = float(self.rect.x)
    self.pos_y = float(self.rect.y)

  def _actualiser_apparence(self):
    self.image.fill((0, 0, 0, 0))
    couleur = OR if self.pv_max > 1 and self.pv == self.pv_max else VERT
    if self.pv_max > 1 and self.pv < self.pv_max:
      couleur = ROUGE
    pygame.draw.rect(
        self.image,
        couleur,
        (2, 4, self.largeur - 4, self.hauteur - 8),
        border_radius=5,
    )
    pygame.draw.rect(self.image, (15, 18, 32), (8, 10, 6, 5))
    pygame.draw.rect(self.image, (15, 18, 32), (self.largeur - 14, 10, 6, 5))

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
    laser = Projectile(
        self.rect.centerx,
        self.rect.bottom + 4,
        VITESSE_LASER_ENNEMI,
        est_ennemi=True,
    )
    projectiles_ennemis.add(laser)