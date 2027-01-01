
import pygame


#funcionamiento de la nave
class Nave():
    imagen = None
    def __init__(self, configuraciones,pantalla):
        self.configuraciones = configuraciones
        self.pantalla = pantalla
        self.height = 100
        self.width = 80
    #cargar imagen rect(rectangle) 
        if Nave.imagen == None:
            imagen = pygame.image.load("Imagenes/Nave_Alien.png").convert_alpha()
            Nave.imagen =  pygame.transform.scale(imagen,
                                              (self.width, self.height))
            
        self.rect = self.imagen.get_rect()
        self.pantalla_rect = pantalla.get_rect()

        #posicion inicial
        self.rect.centery = self.pantalla_rect.centery
        self.rect.centerx = self.pantalla_rect.centerx
        self.rect.bottom = self.pantalla_rect.bottom

        #Almacenar un valor decimal para el centro de la nave
        self.centerx = float(self.rect.centerx)
        self.centery =float(self.rect.centery)

        #funcionamiento del movimiento
        self.moving_right = False
        self.moving_left = False
        self.moving_down = False
        self.moving_up = False
        self.shooting = True

    def update(self):
        #el funcionamiento del movimiento y limitantes
        if self.moving_right and self.rect.right < self.pantalla_rect.right:
            self.centerx += self.configuraciones.factor_velocidad_nave
        if self.moving_left and self.rect.left >0:
            self.centerx -=self.configuraciones.factor_velocidad_nave
        if self.moving_down and self.rect.bottom < self.pantalla_rect.bottom:
            self.centery +=self.configuraciones.factor_velocidad_nave
        if self.moving_up and self.rect.top > (self.pantalla_rect.top /2):
            self.centery -=self.configuraciones.factor_velocidad_nave

        #Actualizarlo desde self.center
        self.rect.centerx = self.centerx
        self.rect.centery = self.centery
    def blitme(self):
        #mostrar la nave en la ubicación
        self.pantalla.blit(self.imagen,self.rect)