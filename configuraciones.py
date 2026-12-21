import pygame
#aqui se asignan todas las configuraciones del juego
class Configuraciones():
    def __init__(self):
        self.screen_width = 800
        self.screen_height = 600
        self.bg = pygame.image.load("Imagenes/Espacio.jpg")
        self.bg =pygame.transform.scale(self.bg, (self.screen_width, self.screen_height))

        #Configuración velocidades de la nave
        self.factor_velocidad_nave = 1.1

        #Configuración de las Balas
        self.bala_factor_velocidad = 0.80
        self.bala_width = 3
        self.bala_height = 15
        self.bala_color = 255,255,0


        self.sonido_bala = pygame.mixer.Sound("Sonidos/sonido_bala.mp3")
        self.sonido_bala.set_volume 
        #las balas máximas permitidas en pantalla
        self.balas_permitidas = 2

        #Extraterrestre configuración  velocidad
        
        self.velocidad_extraterrestre = 0.8

        