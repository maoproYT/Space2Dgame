
import pygame
#from establece el archivo que esta importando
import Funciones_Juego as Fc
from pygame.sprite import Group
from nave import Nave
from configuraciones import Configuraciones
#Trae al extraterrestre
from extraterrestre import Extraterrestre
def run_game():
    pygame.init()
    las_configuraciones = Configuraciones()
    

    #set_mode establece las dimensiones
    pantalla = pygame.display.set_mode((
         las_configuraciones.screen_width,
         las_configuraciones.screen_height))
    
    #set_caption establece la barra de título
    pygame.display.set_caption("el espacio cideral")
    
    navecita = Nave(las_configuraciones,pantalla)
    # Crea un grupo para almacenar las balas
    balas = Group()
    extraterrestre = Extraterrestre(las_configuraciones,pantalla)
    
 
    #bucle inicial del juego
    while True:
          
         Fc.verificar_eventos(las_configuraciones,pantalla,navecita,balas)
         navecita.update()
         

         #Deshacer  balas que salen de la pantalla
         Fc.update_balas(balas)
          
              
         
         Fc.actualizar_pantalla(las_configuraciones,pantalla,navecita,balas,extraterrestre)
        

  

run_game()