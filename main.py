############## EFOLIO B ##################
# Disciplina: Introdução á Inteligência Artificial
# Professor: José Coelho
# Data de entrega: 20.05.2024
# Aluno: Alexandre Soares
# Nr de Aluno: 2101521

from mapa import mapa as mapa
from a_star import a_star as a_star # Chamada do algoritmo A*
from alg_genetico import algoritmo_genetico as algoritmo_genetico # Chamada do algoritmo genetico

#Impressão do mapa a cores
def imprimir_mapa(mapa, estacoes, N, M):
    custos = {
        0: "\033[97m",
        1: "\033[92m",
        2: "\033[93m",
        3: "\033[91m",
        4: "\033[95m",
        5: "\033[94m",
        6: "\033[90m"
    }
    reset_cor = "\033[0m"

    # Iterar sobre cada célula
    for i in range(N):
        for j in range(M):
            distancia_min = min(max(abs(i - est[0]), abs(j - est[1])) for est in estacoes)
            cor = custos.get(distancia_min, "\033[90m")
            print(f"{cor}{mapa[i][j]:2}{reset_cor}", end=" ")
        print()


# Menu principal
def menu():
    algoritmos = {
        1: algoritmo_genetico,
        2: a_star,
    }
    nomes_algoritmos = {
        1: "Algoritmo Genético",
        2: "A*"
    }

    mapa_id = int(input("Escolha o ID do mapa para usar: "))
    if mapa_id not in mapa:
        print("ID de mapa inválido.")
        return
    mapa_selecionado = mapa[mapa_id]
    N = len(mapa_selecionado)
    M = len(mapa_selecionado[0]) if mapa_selecionado else 0

    while True:
        escolha = int(input(
            "Escolha o algoritmo:\n"
            "1. Algoritmo Genético\n"
            "2. A*\n"
            "3. Escolher outro ID de mapa\n"
            "0. Sair\n> "))
        if escolha == 0:
            return
        if escolha == 3:
            menu()
        if escolha in algoritmos:
            if escolha == 1:
                # Executar algoritmo genético
                resultado = algoritmos[escolha](mapa_selecionado)
            else:
                # Executar A*
                resultado = algoritmos[escolha](mapa_selecionado, N, M)

            custo, tempo, geracoes, avaliacoes, estacoes_usadas = resultado

            print(f"\nResultado:")
            print(f"ID Mapa: {mapa_id}")
            print(f"Avaliações: {avaliacoes}")
            print(f"Geracoes: {geracoes}")
            print(f"Custo: {custo}")
            print(f"Tempo: {tempo:.2f} segundos")
            print(f"Algoritmo Usado: {nomes_algoritmos[escolha]}")
            imprimir_mapa(mapa_selecionado, estacoes_usadas, N ,M)
            print(f"\n")
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()
