
import pygame
#from establece el archivo que esta importando
import Funciones_Juego as Fc
from estadisticas import Estadisticas
from pygame.sprite import Group
from nave import Nave
from configuraciones import Configuraciones
#Trae al extraterrestre
def run_game():
    pygame.init()
    las_configuraciones = Configuraciones()
    

    #set_mode establece las dimensiones
    pantalla = pygame.display.set_mode((
         las_configuraciones.screen_width,
         las_configuraciones.screen_height))
    
    #set_caption establece la barra de título
    pygame.display.set_caption("el espacio cideral")

    #Instanciar estadisiticas
    resultados = Estadisticas(las_configuraciones)
    #creacion de navee, balas y extraterrestre
        # Crea un grupo para almacenar las balas

     

    navecita = Nave(las_configuraciones,pantalla)
    balas = Group()
    extraterrestres =  Group()    

    Fc.crear_flota(las_configuraciones,pantalla,extraterrestres, navecita )
    #Framerate
    reloj_de_frames = pygame.time.Clock()
    #bucle inicial del juego
    while True: 
         reloj_de_frames.tick(60) 
         Fc.verificar_eventos(las_configuraciones,pantalla,navecita,balas)
         navecita.update()
         

         #Deshacer  balas que salen de la pantalla
         Fc.update_balas(las_configuraciones,pantalla,navecita,balas, extraterrestres)
         Fc.update_extraterrestres(las_configuraciones,resultados,pantalla,navecita,extraterrestres, balas)
              
         
         Fc.actualizar_pantalla(las_configuraciones,pantalla,navecita,balas, extraterrestres)
        

  

run_game()