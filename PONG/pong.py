import pygame #importar modulo
import random as rd

pygame.init() #inicializar modulo

largura_tela = 800 #definir resolucoes
altura_tela = 600

tela = pygame.display.set_mode((largura_tela, altura_tela)) #criar tela com as resolucoes definidas
pygame.display.set_caption('Pong') #definir legenda da tela

PRETO = (0, 0, 0)
BRANCO = (255, 255, 255) #definir cores usadas

rodando = True #literalmente. rodando = verdadeiro

relogio = pygame.time.Clock() # controla o fps em vez de deixar ao processador

# --- Constantes do Jogo ---
LARGURA_RAQUETE = 15
ALTURA_RAQUETE = 100
VELOCIDADE_RAQUETE = 7

# --- Constantes da Bola ---
RAIO_BOLA = 10
VELOCIDADE_BOLA_X = 5
VELOCIDADE_BOLA_Y = 5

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
    def _init (self, x, y):
        self.rect = pygame.Rect(x - RAIO_BOLA, y - RAIO_BOLA, RAIO_BOLA * 2, RAIO_BOLA * 2) #centraliza a bola no meio
        self.vel_x = VELOCIDADE_BOLA_X * random.choice((1, -1)) #inicializa com velocidade aleatoria e lado aleatorio
        self.vel_y = VELOCIDADE_BOLA_Y * random.choice((1, -1))

    def desenhar(self, tela):
        pygame.draw.ellipse(tela, BRANCO, self.rect) # Desenha um círculo

    def mover(self):
        # Atualiza a posição X e Y com base na velocidade
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y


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
        tela.fill(PRETO)

        raquete1.desenhar(tela)

        raquete2.desenhar(tela)

        bola.desenhar(tela)
        
        # --- 3. Atualização da Tela ---
    # Mostra o que foi desenhado na tela
        pygame.display.flip()
    # Limita o jogo a 60 "frames" por segundo (FPS)
        relogio.tick(60)

    # ... (dentro do 'while rodando') ...
    # --- 4. Lógica do Jogo ---

    # --- NOVO ---
    # Diz para a raquete1 se mover usando W (cima) e S (baixo)
        raquete1.mover(pygame.K_w, pygame.K_s)

        raquete2.mover(pygame.K_UP, pygame.K_DOWN)

        bola.mover()

    # --- 5. Desenho ---
# ... (o resto do loop) ...

pygame.quit()