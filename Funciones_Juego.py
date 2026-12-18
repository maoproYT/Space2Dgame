import sys
import pygame   
from bala import Bala
from extraterrestre import  Extraterrestre
def verificar_eventos_keydown(event, configuraciones, pantalla, nave, balas):
     #pulsaciones de teclas
     if event.key == pygame.K_RIGHT:
          nave.moving_right = True
     if event.key == pygame.K_LEFT:
          nave.moving_left = True
     if event.key == pygame.K_UP:
          nave.moving_up = True
     if event.key == pygame.K_DOWN:
          nave.moving_down = True
     if event.key == pygame.K_SPACE:
          fuego_bala(configuraciones,pantalla,nave,balas)
     elif event.key == pygame.K_q:
          sys.exit()
          

def verificar_eventos_keyup(event,nave):
      #Cuando no se usa el teclado
      if event.key == pygame.K_RIGHT:
          nave.moving_right = False
      if event.key == pygame.K_LEFT:   
          nave.moving_left = False
      if event.key == pygame.K_UP:
          nave.moving_up = False
      if event.key == pygame.K_DOWN:
          nave.moving_down = False

     
def verificar_eventos(configuraciones, pantalla, nave, balas):
    #los 3 casos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            sys.exit()
        elif evento.type == pygame.KEYDOWN:
            verificar_eventos_keydown(evento, configuraciones, pantalla, nave, balas)
        elif evento.type == pygame.KEYUP:
            verificar_eventos_keyup(evento, nave)

             

def actualizar_pantalla(las_configuraciones, pantalla, nave, balas, extraterrestre):
        # .fill establece el color de fondo de una apntalla
        pantalla.blit(las_configuraciones.bg, (0,0))
        #el bucle de salida de las balas
        for bala in balas.sprites():
            bala.draw_bala()
        nave.blitme()
        extraterrestre.blitme()
        


        # permite que se realizen los cambios
        pygame.display.flip()

def update_balas(balas):
     #actualiza la posicion de las balas
     balas.update()
     
              #Deshacer  balas que salen de la pantalla
     for bala in balas.copy():
        if bala.rect.bottom <=0:
            balas.remove(bala)

def fuego_bala(configuraciones,pantalla,nave,balas):
    if len(balas) < configuraciones.balas_permitidas:
        nueva_bala = Bala(configuraciones, pantalla, nave)
        balas.add(nueva_bala)

    