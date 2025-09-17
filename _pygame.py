import pygame

pygame_init()
largura = 800
altura = 600
tela = pygame.display.set_mode((largura,altura))
pygame.display.set_capition("exemplo compygame")
rodando = true
while rodando:
    for evento pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = false

   tela.fill((255,255,255))
   #aqui voce desenha os elementos graficos
   pygame.display.update

pygame.quit() 