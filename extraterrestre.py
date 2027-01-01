import pygame
from pygame.sprite import Sprite
class Extraterrestre(Sprite):
    image = None
    def __init__(self,configuraciones,pantalla):
        super(Extraterrestre,self).__init__()
 
        self.pantalla = pantalla
        self.configuraciones = configuraciones


        #cargar la imagen del extraterrestre y sus dimensiones
        self.extraterreste_width = 70
        self.extraterreste_lenght = 60
        if Extraterrestre.image is None:
            image = pygame.image.load("Imagenes/extraterrestre.png").convert_alpha()
            Extraterrestre.image = pygame.transform.scale(image ,
                                                           (self.extraterreste_width, 
                                                            self.extraterreste_lenght))
        self.rect = self.image .get_rect()
        self.pantalla_rect = self.pantalla.get_rect()

        #Establecer posicion inicial

        self.rect.x = self.extraterreste_width
        self.rect.y = self.extraterreste_lenght
        self.x = float(self.rect.x)

    def blitme(self):
        #Mostrar extraterrestre en la pantalla
        self.pantalla.blit(self.image ,self.rect  )
        #mueve el extraterrestre a la derecha

    def revisar_bordes(self):
        self.pantalla_rect = self.pantalla.get_rect()
        if self.rect.right > self.pantalla_rect.right:
            return True
        elif self.rect.left <= 0:
            return True

            
    def update(self):
        self.x += (self.configuraciones.velocidad_extraterrestre
                    * self.configuraciones.grupo_direccion) 
        self.rect.x = self.x