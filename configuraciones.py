import pygame
#aqui se asignan todas las configuraciones del juego
class Configuraciones():
    def __init__(self):
        self.screen_width = 800
        self.screen_height = 600
        self.bg = pygame.image.load("Imagenes/Espacio.jpg")
        self.bg =pygame.transform.scale(self.bg, (self.screen_width, self.screen_height))

        #Configuración velocidades de la nave
        self.factor_velocidad_nave = 0.5