import pygame
from pygame.sprite import Sprite
class Extraterrestre():
    def __init__(self,configuraciones,pantalla):
        super(Extraterrestre,self).__init__()
        self.pantalla = pantalla
        self.configuraciones = configuraciones


        #cargar la imagen del extraterrestre y sus dimensiones
        self.extraterreste_width = 80
        self.extraterreste_lenght = 100
        self.extraterreste_appearence = pygame.image.load("Imagenes/extraterrestre.png")
        self.extraterreste_appearence = pygame.transform.scale(self.extraterreste_appearence,(self.extraterreste_width, self.extraterreste_lenght))
        self.rect = self.extraterreste_appearence.get_rect()
        self.pantalla_rect = self.pantalla.get_rect()

        #Establecer posicion inicial

        self.rect.x = self.extraterreste_width
        self.rect.y = self.extraterreste_lenght
        self.x = float(self.rect.x)

    def blitme(self):
        #Mostrar extraterrestre en la pantalla
        self.pantalla.blit(self.extraterreste_appearence,self.rect  )