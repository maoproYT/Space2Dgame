import sys
import pygame   
from bala import Bala
from time import sleep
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

             

def actualizar_pantalla(las_configuraciones, pantalla, nave, balas, extraterrestres):
        # .fill establece el color de fondo de una apntalla
        pantalla.blit(las_configuraciones.bg, (0,0))
        #el bucle de salida de las balas
        for bala in balas.sprites():
            bala.draw_bala()
        nave.blitme()
        extraterrestres.draw(pantalla)
        


        # permite que se realizen los cambios
        pygame.display.flip()

def update_balas(configuraciones,pantalla,nave,balas, extraterrestres):
     #actualiza la posicion de las balas
     balas.update()
     
              #Deshacer  balas que salen de la pantalla
     for bala in balas.copy():
        if bala.rect.bottom <=0:
            balas.remove(bala)

     check_bala_colision(configuraciones,pantalla,nave,extraterrestres,balas)
        #y si hago daño
        
             
def check_bala_colision(configuraciones,pantalla,nave,extraterrestres,balas):
    colisiones = pygame.sprite.groupcollide(balas, extraterrestres, True, True)
    for choque in colisiones.values():
        for extraterrestre in choque:
            configuraciones.sonido_choque.play(maxtime = 300)
    if len(extraterrestres) == 0:
             ##destrur balas existentes y crea nueva flota
        balas.empty()
        crear_flota(configuraciones,pantalla,extraterrestres,nave  )
    






def fuego_bala(configuraciones,pantalla,nave,balas):
    if len(balas) < configuraciones.balas_permitidas:
        nueva_bala = Bala(configuraciones, pantalla, nave)
        balas.add(nueva_bala)
        configuraciones.sonido_bala.play(maxtime = 500)

def obtener_numero_extraterrestre(configuraciones,extraterrestre_width):
    #establece el numero de extraterrestres por fila
    espacio_disponible_x = configuraciones.screen_width - extraterrestre_width
    numero_extraterrestre_x = int(espacio_disponible_x / (1.5 * extraterrestre_width))
    return numero_extraterrestre_x

def obtener_numero_filas(configuraciones,nave_height,extraterrestre_height):
    #la cantidad de finlas que caben en la pantalla
    espacio_disponible_y = (configuraciones.screen_height - (3* extraterrestre_height) - nave_height)
    numero_filas = int(espacio_disponible_y / (2 * extraterrestre_height))
    return numero_filas

def crear_extraterrestre(configuraciones,pantalla,extraterrestres,extraterrestre_numero, numero_fila):
    extraterrestre = Extraterrestre(configuraciones, pantalla)
    extraterrestre_width = extraterrestre.rect.width
    extraterrestre.x = extraterrestre_width + 1.5 * extraterrestre_width * extraterrestre_numero
    extraterrestre.rect.x = extraterrestre.x
    extraterrestre.rect.y = extraterrestre.rect.height + 2 * extraterrestre.rect.height * numero_fila
    extraterrestres.add(extraterrestre)

def crear_flota(configuraciones,pantalla,extraterrestres,nave):
    extraterrestre = Extraterrestre(configuraciones, pantalla)
    numero_extraterrestre_x = obtener_numero_extraterrestre(configuraciones, extraterrestre.rect.width)
    numero_filas = obtener_numero_filas(configuraciones, nave.rect.height, extraterrestre.rect.height)
    #crear fila de aliens
    for numero_fila in range(numero_filas):
        for extraterrestre_numero in range(numero_extraterrestre_x):
           crear_extraterrestre(configuraciones,pantalla,extraterrestres,extraterrestre_numero,numero_fila)

def update_extraterrestres(configuraciones,estadisticas,pantalla,nave,extraterrestres,balas):
    #actualiza la posición de todos los extraterrestres
    revisar_bordes(configuraciones,extraterrestres)
    extraterrestres.update()

    if pygame.sprite.spritecollideany(nave,extraterrestres):
            nave_daño(configuraciones, estadisticas,pantalla,nave,extraterrestres,balas)


            
def cambiar_direccion(configuraciones, extraterrestres):
    for extraterrestre in extraterrestres.sprites():
        extraterrestre.rect.y += configuraciones.velocidad_caida
    configuraciones.grupo_direccion *= -1

def nave_daño(configuraciones, estadisticas,pantalla,nave,extraterrestres,balas):
    #responde al daño recibido 
    estadisticas.naves_restantes -= 1

    #vacia la lista de extraterrestres y balas
    extraterrestres.empty()
    balas.empty()

    #crea una nueva flota y centra la nave
    crear_flota(configuraciones,pantalla,extraterrestres,nave)
    nave.centrar_nave()

    #Pausa
    sleep(0.5)

def revisar_bordes(configuraciones, extraterrestres):
    for extraterrestre in extraterrestres.sprites():
        if extraterrestre.revisar_bordes():
            cambiar_direccion(configuraciones, extraterrestres)
            break