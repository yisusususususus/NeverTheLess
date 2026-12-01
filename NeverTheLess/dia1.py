import pygame
import sys
import pygame.locals
import math
import time
import dias
import lista_nombre
import fondos
import boton
# Iniciar programa
pygame.init()

lista_fondos=fondos.fondo1()
lista_cambiodias=[3,7,13,15,17,21]
lista_dialogodia1= dias.dialogo1()
lista_opcionesA=dias.Opciones_A()
lista_opcionesB=dias.Opciones_B()
lista_personaje= lista_nombre.dialogo1()
lista_opcionespersonajeA=lista_nombre.Opciones_A()
lista_opcionespersonajeB=lista_nombre.Opciones_B()
OpcionA=0
OpcionB=0
# crear ventana
screen = pygame.display.set_mode((1920, 1080))
# Fuente de letra
texto = pygame.font.SysFont("Arial", 25)
################MENU########################
#variables
game_paused = False

portada_img = pygame.image.load("NeverTheLess/portadahorizontal.png")
#definir fuentes
font = pygame.font.SysFont("arialblack", 40)

#definir colors
text_col = (255,255,255)

#cargar boton
continuar_img = pygame.image.load("NeverTheLess/botoncontinuar.png")
salir_img = pygame.image.load("NeverTheLess/botonsalir.png")

#crear boton
continuar_boton = boton.boton(820, 200, continuar_img, 1) 
salir_boton = boton.boton(820, 600, salir_img, 1)

def draw_text(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    screen.blit(portada_img, [0, 0])
    

#bucle del juego
run = True
while run:
     
    screen.fill((0,0,0))
    draw_text("presiona espacio para pausar", font, text_col, 780, 450)

    #controlador
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                #game_paused = True
                run = False
        if event.type == pygame.QUIT:
            run = False

        fuente = pygame.font.Font(None, 20)
    pygame.display.update() 



# Fondo
screen.fill((0,0,0))
fondo = pygame.image.load("NeverTheLess/Fondos/fondo1-1.png")
screen.blit(fondo, (500, 100))

# Título
pygame.display.set_caption("Nevertheless")

white = (255, 255, 255)

# Recuadro de texto
pygame.draw.rect(screen, white, (500, 700, 953, 200), 1)
# Recuadro del diálogo (nonbre personaje)
pygame.draw.rect(screen, white, (500, 625, 250, 50), 2)
# Recuadro dias
pygame.draw.rect(screen, white, (500, 28, 100, 50), 2)

def mostrartexto(t):
    pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(501, 701, 951, 198))
    texto1 = texto.render(t, 1, (255, 255, 255))
    screen.blit(texto1, (515, 715))

def nombre_personaje(n):
    pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(502, 628, 220, 45))
    nombre = texto.render(n, 1, (255, 255, 255))
    screen.blit(nombre, (515, 638))

def hit_Buton(screen):
    pygame.draw.rect(screen, white, (1300, 930, 153, 50), 2)
    hit_button = pygame.Rect(1307, 938, 140, 30)
    # Set the font for the button text
    font = pygame.font.SysFont("Arial", 25)
    # Set the text for the button
    hit_text = font.render("Siguiente", True, (255, 255, 255))
    # Draw the button on the screen
    pygame.draw.rect(screen, (0, 0, 0), hit_button)
    screen.blit(hit_text, (1328, 940))
    return hit_button

def hit_Opciona(screen, A):
    pygame.draw.rect(screen, white, (500, 450, 953, 50), 1)
    hit_opciona = pygame.Rect(502, 453, 950, 45)
    # Set the font for the button text
    font = pygame.font.SysFont("Arial", 25)
    # Set the text for the button
    hit_text = font.render(lista_opcionesA[A], True, (255, 255, 255))
    # Draw the button on the screen
    pygame.draw.rect(screen, (0, 0, 0), hit_opciona)
    screen.blit(hit_text, (515, 460))
    return hit_opciona

def hit_Opcionb(screen, B):
    pygame.draw.rect(screen, white, (500, 525, 953, 50), 1)
    hit_opcionb = pygame.Rect(502, 528, 950, 45)
    # Set the font for the button text
    font = pygame.font.SysFont("Arial", 25)
    # Set the text for the button
    hit_text = font.render(lista_opcionesB[B], True, (255, 255, 255))
    # Draw the button on the screen
    pygame.draw.rect(screen, (0, 0, 0), hit_opcionb)
    screen.blit(hit_text, (515, 535))
    return hit_opcionb
def borrarOpciones(screen):
    pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(500, 450, 953, 50))
    pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(500, 525, 953, 50))

def cambiarfondo(n_fondo):
    lista_fondos = [n_fondo]
    screen.blit(fondo, (500, 100))
    for x in range(1,3):
        lista_fondos[x]
def cambiodia(screen):
    pygame.draw.rect(screen, (0, 0, 0), pygame.Rect(515, 33, 70, 40))
    Diax = texto.render("Día "+str(numeroDias), 1, (255, 255, 255))
    screen.blit(Diax, (515, 41))



running = True
x=0 
y=0
z=0
numeroDias= int(1)
botones=False
mostrartexto("Voy tarde el primer día...")
nombre_personaje("Irelia")
while running:
    for event in pygame.event.get():
        pos=pygame.mouse.get_pos()
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.QUIT:
            running = False
        cambiodia(screen)
        
        hit_button = hit_Buton(screen)
        
        if pygame.mouse.get_pressed()[0]:
            if hit_button.collidepoint(pygame.mouse.get_pos()) and event.type == pygame.MOUSEBUTTONDOWN:
                mostrartexto(lista_dialogodia1[x])
                nombre_personaje(lista_personaje[x])
                fondo = pygame.image.load("NeverTheLess/Fondos/"+lista_fondos[x])
                screen.blit(fondo, (500, 100))
                pygame.display.update()
                if((len(lista_dialogodia1)==x+1)) or (len(lista_dialogodia1)==x):
                    hit_opciona = hit_Opciona(screen, OpcionA)
                    hit_opcionb = hit_Opcionb(screen, OpcionB)
                    OpcionA+=1
                    OpcionB+=1
                    if y == lista_cambiodias[z]:
                        numeroDias+=1
                        z+=1
                    y+=1
                    botones=True
                x+=1
               
                print(x)
        if botones:
            x=0
            if hit_opciona.collidepoint(pygame.mouse.get_pos()) and event.type == pygame.MOUSEBUTTONDOWN:
                lista_dialogodia1=dias.opciones("A", y) 
                lista_fondos = fondos.opciones("A", y)
                lista_personaje=lista_nombre.opciones("A", y) 
                mostrartexto(lista_dialogodia1[x])    
                nombre_personaje(lista_personaje[x])
                fondo = pygame.image.load("NeverTheLess/Fondos/"+lista_fondos[x])
                screen.blit(fondo, (500, 100))
                x+=1
                borrarOpciones(screen)
                botones=False
            if hit_opcionb.collidepoint(pygame.mouse.get_pos()) and event.type == pygame.MOUSEBUTTONDOWN:
                lista_dialogodia1=dias.opciones("B", y)
                lista_personaje=lista_nombre.opciones("B", y) 
                lista_fondos = fondos.opciones("B", y)
                mostrartexto(lista_dialogodia1[x])
                nombre_personaje(lista_personaje[x])
                fondo = pygame.image.load("NeverTheLess/Fondos/"+lista_fondos[x])
                screen.blit(fondo, (500, 100))
                x+=1
                borrarOpciones(screen)
                botones=False
       
    pygame.display.update()
