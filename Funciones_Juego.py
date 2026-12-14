import sys
import pygame   

def verificar_eventos_keydown(event,nave):
     #pulsaciones de teclas
     if event.key == pygame.K_RIGHT:
          nave.moving_right = True
     if event.key == pygame.K_LEFT:
          nave.moving_left = True
     if event.key == pygame.K_UP:
          nave.moving_up = True
     if event.key == pygame.K_DOWN:
          nave.moving_down = True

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
     
def verificar_eventos(nave):
    #responder al uso del teclado
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            
            sys.exit()

        elif evento.type == pygame.KEYDOWN:
             verificar_eventos_keydown(evento,nave)

        elif evento.type == pygame.KEYUP:
             verificar_eventos_keyup(evento,nave)  

             

def actualizar_pantalla(las_configuraciones,pantalla,nave):
        # .fill establece el color de fondo de una apntalla
        pantalla.blit(las_configuraciones.bg, (0,0))

        nave.blitme()


        # permite que se realizen los cambios
        pygame.display.flip()



    