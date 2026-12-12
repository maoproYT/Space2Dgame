
import pygame
#from establece el archivo que esta importando
import Funciones_Juego as Fc
from nave import Nave
from configuraciones import Configuraciones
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
    

    

    #bucle inicial del juego
    while True:

         Fc.verificar_eventos(navecita)
         navecita.update()
         Fc.actualizar_pantalla(las_configuraciones,pantalla,navecita)
        

  

run_game()