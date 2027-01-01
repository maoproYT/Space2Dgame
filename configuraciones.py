import pygame
#aqui se asignan todas las configuraciones del juego
class Configuraciones():
    def __init__(self):
        self.screen_width = 800
        self.screen_height = 600
        self.bg = pygame.image.load("Imagenes/Espacio.jpg")
        self.bg =pygame.transform.scale(self.bg, (self.screen_width, self.screen_height))

        #Configuración velocidades de la nave
        self.factor_velocidad_nave = 10
        self.cantidad_naves = 3

        #Configuración de las Balas
        self.bala_factor_velocidad = 10
        self.bala_width = 3
        self.bala_height = 15
        self.bala_color = 100,255,0


        self.sonido_bala = pygame.mixer.Sound("Sonidos/sonido_bala.mp3")
        self.sonido_choque = pygame.mixer.Sound("Sonidos/Explosion_Choque.mp3")
        self.sonido_bala.set_volume 
        #las balas máximas permitidas en pantalla
        self.balas_permitidas = 3

        #Extraterrestre configuración  velocidad si es positiva derecha, negativa izquierda
        self.velocidad_extraterrestre = 3
           #es la velocidad de caida
        self.velocidad_caida = 10
        self.grupo_direccion = 1
        #es la velocidad de caida
        
        #sonido colision muerte
        self.muerte = ("Sonidos/muerte.mp3")