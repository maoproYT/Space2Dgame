import pygame
from pygame.sprite import Sprite


#Balassssss
class Bala( Sprite):
    def __init__(self, configuraciones, pantalla, nave):
        super(Bala,self).__init__()
        self.pantalla =pantalla

        #crear un rect de bala

        self.rect = pygame.Rect(0,0, configuraciones.bala_width,configuraciones.bala_height)
        self.rect.centerx  = nave.rect.centerx
        self.rect.top = nave.rect.top

        #Almacena la posicion de la bala como un valor decimal
        self.y = float(self.rect.y)
        self.color = configuraciones.bala_color
        self.factor_velocidad = configuraciones.bala_factor_velocidad

    #Simplemente como las dimensiones son inversas pues es -y para la dirección de la bala
    def update(self):
        self.y -= self.factor_velocidad
        self.rect.y = self.y 
    
    def draw_bala(self):
        #la apariencia de la bala y caracteristicas
        pygame.draw.rect(self.pantalla,self.color, self.rect)
