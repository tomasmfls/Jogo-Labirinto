import os
import time

labirinto = [
    [1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,1,0,0,0,0,1],
    [1,0,1,0,1,0,1,1,0,1],
    [1,0,1,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,1,0,1,0,1],
    [1,1,1,1,0,1,0,1,0,1],
    [1,0,0,1,0,0,0,1,0,1],
    [1,0,0,0,0,1,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1],
]

player_x, player_y = 1, 1
saida_x, saida_y = 8, 8

nome = input("Digite seu nome: ")

inicio = time.time()

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def desenhar():
    for y in range(len(labirinto)):
        for x in range(len(labirinto[y])):
            if x == player_x and y == player_y:
                print("P", end=" ")
            elif x == saida_x and y == saida_y:
                print("S", end=" ")
            elif labirinto[y][x] == 1:
                print("#", end=" ")
            else:
                print(".", end=" ")
        print()

def salvar_pontuacao(nome, pontos):
    with open("ranking.txt", "a") as f:
        f.write(f"{nome},{pontos}\n")

def mostrar_ranking():
    try:
        with open("ranking.txt", "r") as f:
            linhas = f.readlines()

        ranking = []
        for linha in linhas:
            nome, pontos = linha.strip().split(",")
            ranking.append((nome, int(pontos)))

        ranking.sort(key=lambda x: x[1], reverse=True)

        print("\n=== RANKING ===")
        for i, (n, p) in enumerate(ranking[:10], 1):
            print(f"{i}. {n} - {p}")
    except:
        print("Nenhum ranking disponível.")



while True:
    limpar_tela()
    desenhar()

    print("\nUse W A S D para mover (ou Q para sair)")
    movimento = input("Movimento: ").lower()

    novo_x, novo_y = player_x, player_y

    if movimento == 'w':
        novo_y -= 1
    elif movimento == 's':
        novo_y += 1
    elif movimento == 'a':
        novo_x -= 1
    elif movimento == 'd':
        novo_x += 1
    elif movimento == 'q':
        print("Saindo...")
        break

    if labirinto[novo_y][novo_x] == 0:
        player_x, player_y = novo_x, novo_y

    if player_x == saida_x and player_y == saida_y:
        fim = time.time()
        tempo = int(fim - inicio)
        pontos = max(0, 100 - tempo)

        limpar_tela()
        print(f"Parabéns, {nome}!")
        print(f"Tempo: {tempo}s")
        print(f"Pontuação: {pontos}")

        salvar_pontuacao(nome, pontos)
        mostrar_ranking()
        break