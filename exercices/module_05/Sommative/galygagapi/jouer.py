import pygame
from ennemi import Ennemi
from joueur import Joueur
from projectile import Projectile
from settings import (
    CYAN,
    DELAI_TIR,
    HAUTEUR,
    HAUTEUR_JOUEUR,
    LARGEUR,
    LARGEUR_JOUEUR,
    ROUGE,
    VIES_JOUEUR,
    VITESSE_JOUEUR,
    VITESSE_LASER,
)

class Joueur(pygame.sprite.Sprite):

  def __init__(self, x, y):
    super().__init__()
    self.image = pygame.Surface(
        (LARGEUR_JOUEUR, HAUTEUR_JOUEUR), pygame.SRCALPHA
    )
    self._dessiner_vaisseau()
    self.rect = self.image.get_rect(topleft=(x, y))
    self.pos_x = float(self.rect.x)
    self.vitesse = VITESSE_JOUEUR
    self.vies = VIES_JOUEUR
    self.recharge = 0.0
    self.temps_invulnerable = 0.0

  def _dessiner_vaisseau(self):
    nez = (LARGEUR_JOUEUR // 2, 0)
    aile_gauche = (0, HAUTEUR_JOUEUR)
    aile_droite = (LARGEUR_JOUEUR, HAUTEUR_JOUEUR)
    pygame.draw.polygon(self.image, CYAN, [nez, aile_gauche, aile_droite])
    habitacle = pygame.Rect(
        LARGEUR_JOUEUR // 2 - 4, HAUTEUR_JOUEUR // 2 - 2, 8, 12
    )
    pygame.draw.rect(self.image, ROUGE, habitacle)

  def mettre_a_jour(self, dt, touches):
    if self.recharge > 0.0:
      self.recharge = max(0.0, self.recharge - dt)
    if self.temps_invulnerable > 0.0:
      self.temps_invulnerable = max(0.0, self.temps_invulnerable - dt)

    if touches[pygame.K_LEFT] or touches[pygame.K_a]:
      self.pos_x -= self.vitesse * dt
    if touches[pygame.K_RIGHT] or touches[pygame.K_d]:
      self.pos_x += self.vitesse * dt

    self.pos_x = max(0.0, min(self.pos_x, float(LARGEUR - LARGEUR_JOUEUR)))
    self.rect.x = int(self.pos_x)
    self.rect.y = HAUTEUR - HAUTEUR_JOUEUR - 28

    if self.temps_invulnerable > 0.0:
      visible = int(self.temps_invulnerable * 12) % 2 == 0
      self.image.set_alpha(255 if visible else 90)
    else:
      self.image.set_alpha(255)

  def tirer(self, projectiles_joueur):
    if self.recharge <= 0.0:
      self.recharge = DELAI_TIR
      laser = Projectile(
          self.rect.centerx,
          self.rect.top - 4,
          -VITESSE_LASER,
          est_ennemi=False,
      )
      projectiles_joueur.add(laser)

  def subir_degats(self):
    if self.temps_invulnerable <= 0.0:
      self.vies -= 1
      self.temps_invulnerable = 1.2
      return True
    return False