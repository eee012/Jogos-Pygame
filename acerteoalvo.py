import pygame 
import random as rd

pygame.init()
pygame.mixer.init()

pygame.mixer.music.load("John Carpenter - Halloween 1978  (main Theme) - Rodrigo Cantillano.mp3")
pygame.mixer.music.set_volume(0.5)  
pygame.mixer.music.play(-1)  

LARGURATELA = 800
ALTURATELA = 600
TAMANHO_ALVO = 25

tela = pygame.display.set_mode((LARGURATELA, ALTURATELA))
pygame.display.set_caption('Acerto o alvo')

alvo_rect = pygame.Rect(375, 275, TAMANHO_ALVO, TAMANHO_ALVO) # x, y, largura, altura

PRETO = (0, 0, 100)
VERMELHO = (255, 0, 0)
RANDOM_SIZE = rd.randint(5, 50)
BRANCO = (255, 255, 255)

imagem_susto = pygame.image.load("hqdefault.jpg")
imagem_susto = pygame.transform.scale(imagem_susto, (LARGURATELA, ALTURATELA))

random_color = VERMELHO

relogio = pygame.time.Clock()
rodando = True
Susto = False

pontos = 0
fonte = pygame.font.SysFont("bahnscript", 35)

som_jump = pygame.mixer.Sound("video-de-susto-da-menina-do-filme-o-exorcista (mp3cut.net).mp3")


while rodando:
    # 1 evento
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if alvo_rect.collidepoint(event.pos):
                #calcula uma nova posicao no eixo x (horizontal) aleatoria
                tamanho_novo = rd.randint(15, 60)
                alvo_rect.x = rd.randrange(0, LARGURATELA - TAMANHO_ALVO)
                alvo_rect.y = rd.randrange(0, ALTURATELA - TAMANHO_ALVO)


                alvo_rect.width = tamanho_novo
                alvo_rect.height = tamanho_novo
               

                pontos += 50
                random_color = (rd.randint(0, 255), rd.randint(0, 255), rd.randint(0, 255))

                if pontos >= 1000 and not Susto:
                    pygame.mixer.music.stop()
                    som_jump.play()
                    Susto = True


            else:
                pontos -= 20
                if pontos < 0:
                    pontos = 0
    # 2 logica (jogo)

    #3 desenho de tela 
    tela.fill(PRETO)
    texto_pontos = fonte.render(f"Pontos: {pontos}", True, BRANCO) #trasnforma o texto em imagem. branco indica cor, a variavel pontos e por fim o true controla o anti aliasing
    tela.blit(texto_pontos, (10, 10)) #texto pontos e depois seria X, Y

    pygame.draw.rect(tela, random_color, alvo_rect)

    if Susto == True:
        tela.blit(imagem_susto, (0, 0))

    #4 atualizacoes
    pygame.display.flip()
    relogio.tick(60)
