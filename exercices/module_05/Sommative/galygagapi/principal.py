import random
import sys
import pygame
from ennemi import Ennemi
from joueur import Joueur
    BLANC,
    COULEUR_FOND,
    CYAN,
    HAUTEUR,
    IPS,
    LARGEUR,
    NIVEAUX,
    OR,
    ROUGE,
)

def creer_formation(num_niveau):
  groupe = pygame.sprite.Group()

          )
  return groupe


def main():
  pygame.init()
  ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
  horloge = pygame.time.Clock()

  ennemis = pygame.sprite.Group()

    ennemis.empty()
    ennemis.add(creer_formation(niveau).sprites())

    dt = min(horloge.tick(IPS) / 1000.0, 0.05)
            pygame.K_RETURN,
            pygame.K_SPACE,
        ):
          etat = "JEU"

    touches = pygame.key.get_pressed()
    ecran.fill(COULEUR_FOND)

    if etat == "ACCUEIL":
      )
      )
      )

    elif etat == "JEU":
      joueur.mettre_a_jour(dt, touches)
      if touches[pygame.K_SPACE]:


      touche_bord = False
      for ennemi in ennemis:
        ennemi.deplacer_horizontalement(dt)
      if touche_bord:
        for ennemi in ennemis:
          ennemi.descendre()


              score += ennemi.points

        etat = "FIN_PARTIE"

      for ennemi in ennemis:
        if (
            ennemi.rect.colliderect(joueur.rect)
            or ennemi.rect.bottom >= HAUTEUR - 20
        ):
          break

        niveau += 1
        ennemis.add(creer_formation(niveau).sprites())

      ennemis.draw(ecran)

      hud = (
      )

      )
      )

    pygame.display.flip()


if __name__ == "__main__":
  main()