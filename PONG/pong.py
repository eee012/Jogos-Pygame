import pygame #importar modulo
import random as rd

pygame.init() #inicializar modulo

largura_tela = 800 #definir resolucoes
altura_tela = 600

tela = pygame.display.set_mode((largura_tela, altura_tela)) #criar tela com as resolucoes definidas
pygame.display.set_caption('Pong') #definir legenda da tela

PRETO = (0, 0, 0)
BRANCO = (255, 255, 255) #definir cores usadas

fonte_pontos = pygame.font.Font(None, 74)
fonte_vencedor = pygame.font.Font(None, 80)

rodando = True #literalmente. rodando = verdadeiro

relogio = pygame.time.Clock() # controla o fps em vez de deixar ao processador

# --- Constantes do Jogo ---
LARGURA_RAQUETE = 15
ALTURA_RAQUETE = 100
VELOCIDADE_RAQUETE = 7
PONTOS_PARA_VENCER = 5

# --- Constantes da Bola ---
RAIO_BOLA = 10
VELOCIDADE_BOLA_X = 5
VELOCIDADE_BOLA_Y = 5

pontos_1 = 0
pontos_2 = 0

# ... (pontos_1 e pontos_2) ...

vencedor = None # Começa sem vencedor

class Raquete: 
    def __init__(self, x, y):#define os dados iniciais de cada objeto automaticamente no momento em que ele é criado.
        self.rect = pygame.Rect(x, y, LARGURA_RAQUETE, ALTURA_RAQUETE)  
    def desenhar(self, tela): #inicializa atributo do objeto (construtor)
        pygame.draw.rect(tela, BRANCO, self.rect)
    def mover(self, tecla_cima, tecla_baixo):
        # Pega um "dicionário" de todas as teclas que estão pressionadas
        teclas = pygame.key.get_pressed()

        # Checa a tecla CIMA E se a raquete não saiu da tela
        if teclas[tecla_cima] and self.rect.top > 0:
            self.rect.y -= VELOCIDADE_RAQUETE
        # Checa a tecla BAIXO E se a raquete não saiu da tela
        if teclas[tecla_baixo] and self.rect.bottom < altura_tela:
            self.rect.y += VELOCIDADE_RAQUETE

class Bola:
    def __init__ (self, x, y):
        self.rect = pygame.Rect(x - RAIO_BOLA, y - RAIO_BOLA, RAIO_BOLA * 2, RAIO_BOLA * 2) #centraliza a bola no meio
        self.vel_x = VELOCIDADE_BOLA_X * rd.choice((1, -1)) #inicializa com velocidade aleatoria e lado aleatorio
        self.vel_y = VELOCIDADE_BOLA_Y * rd.choice((1, -1))

    def desenhar(self, tela):
        pygame.draw.ellipse(tela, BRANCO, self.rect) # Desenha um círculo

    def mover(self):
        # Atualiza a posição X e Y com base na velocidade
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y

    def verificar_colisao(self, raquete1, raquete2):
        # COLISAO COM PAREDES CIMA E BAIXO 
        if self.rect.top <= 0 or self.rect.bottom >= altura_tela:
            self.vel_y *= -1 # Inverte a direção Y

                # Colisão com raquetes
        # 'colliderect' verifica se dois retângulos se tocam
        if self.rect.colliderect(raquete1) or self.rect.colliderect(raquete2):
            self.vel_x *= -1 # Inverte a direção X

    def resetar(self):
        # Move a bola de volta ao centro
        self.rect.x = largura_tela / 2 - RAIO_BOLA
        self.rect.y = altura_tela / 2 - RAIO_BOLA
        # Inverte a direção (para quem pontuou sacar) e dá uma pausa
        self.vel_x *= -1
        self.vel_y = VELOCIDADE_BOLA_Y * rd.choice((1, -1))
        pygame.time.delay(500) # Pausa por 0.5 seg
# --- Objetos do Jogo ---
# Cria a raquete1 a partir da classe Raquete
# Posição: 10 pixels da esquerda, e centralizada na altura
raquete1 = Raquete(10, altura_tela / 2 - ALTURA_RAQUETE / 2) #X, Y

# --- NOVO ---
# Posição: 10 pixels da direita, e centralizado
raquete2 = Raquete(largura_tela - LARGURA_RAQUETE - 10, altura_tela / 2 - ALTURA_RAQUETE / 2)

bola = Bola(largura_tela / 2, altura_tela / 2)

while rodando: #ENQUANTO roda..
    # --- 1. Eventos ---
    # Verifica se o usuário fez alguma coisa
        for event in pygame.event.get(): #verifica eventos (qualquer coisa que acontece)
            if event.type == pygame.QUIT: #CASO aperte X...
                rodando = False #rodando deixa de rodar

    # --- 2. Desenho ---
    # Limpa a tela pintando de preto
    # --- 5. Desenho ---
        tela.fill(PRETO)
    # Desenha a linha central
        pygame.draw.aaline(tela, BRANCO, (largura_tela/2, 0), (largura_tela/2, altura_tela))

    # --- NOVO: Lógica de Desenho ---
        if vencedor:
        # Se tem um vencedor, mostra a mensagem de vitória
            texto = fonte_vencedor.render(f"{vencedor} VENCEU!", True, BRANCO)
            tela.blit(texto, (largura_tela/2 - texto.get_width()/2, altura_tela/2 - texto.get_height()/2))
        else:
        # Se o jogo está rolando, desenha o jogo
            raquete1.desenhar(tela)
            raquete2.desenhar(tela)
            bola.desenhar(tela)

        # Desenha a pontuação
            texto_p1 = fonte_pontos.render(str(pontos_1), True, BRANCO)
            tela.blit(texto_p1, (largura_tela/4, 20))
            texto_p2 = fonte_pontos.render(str(pontos_2), True, BRANCO)
            tela.blit(texto_p2, (largura_tela * 3/4 - texto_p2.get_width(), 20))
    # --- Fim da Modificação ---


        # --- 3. Atualização da Tela ---
    # Mostra o que foi desenhado na tela
        pygame.display.flip()
    # Limita o jogo a 60 "frames" por segundo (FPS)
        relogio.tick(60)

    # ... (dentro do 'while rodando') ...
    # --- 4. Lógica do Jogo ---

    # --- NOVO: Checa se o jogo deve rodar ---
        if not vencedor:
        # (Indente todo o bloco abaixo para ficar dentro do 'if')
            raquete1.mover(pygame.K_w, pygame.K_s)
            raquete2.mover(pygame.K_UP, pygame.K_DOWN)
            bola.mover()
            bola.verificar_colisao(raquete1.rect, raquete2.rect)

        # Lógica de Pontuação
        if bola.rect.left < 0:
            pontos_2 += 1
            bola.resetar()
        if bola.rect.right > largura_tela:
            pontos_1 += 1
            bola.resetar()

        # --- NOVO: Lógica de Vitória ---
        if pontos_1 >= PONTOS_PARA_VENCER:
            vencedor = "Jogador 1"
        if pontos_2 >= PONTOS_PARA_VENCER:
            vencedor = "Jogador 2"
    # --- 5. Desenho ---
# ... (o resto do loop) ...

pygame.quit()