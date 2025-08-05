import random
import time

def calcular_custo(mapa, estacoes):
    custos = {
        0: 0,
        1: 0,
        2: 1,
        3: 2,
        4: 4,
        5: 8,
        6: 10
    }
    # Calcula o número total de famílias no mapa
    total_familias = sum(sum(row) for row in mapa)
    custo_total_deslocacao = 0

    # Calcula o custo total baseado na distância da estação mais próxima
    for i in range(len(mapa)):
        for j in range(len(mapa[0])):
            if mapa[i][j] > 0:
                distancia_min = float('inf')
                for estacao in estacoes:
                    distancia = max(abs(estacao[0] - i), abs(estacao[1] - j))
                    distancia_min = min(distancia_min, distancia)
                custo = custos.get(distancia_min, 10)
                custo_total_deslocacao += custo * mapa[i][j]
    if total_familias == 0:
        return float('inf'), 0, 0

    # Calculcar custo médio, e implementação da função do enunciado
    custo_medio = custo_total_deslocacao / total_familias
    custo_formula = int(1000 * len(estacoes) + 100 * custo_medio)
    return custo_formula, custo_total_deslocacao, total_familias

# Verifica e ajusta a configuração, para manter custo médio <= 3
def verifica_e_ajusta_estacoes(mapa, estacoes, max_estacoes):
    custo, custo_total_deslocacao, total_familias = calcular_custo(mapa, estacoes)
    custo_medio = custo_total_deslocacao / total_familias
    while custo_medio >= 3 and len(estacoes) < max_estacoes:
        nova_estacao = (random.randint(1, len(mapa) - 1), random.randint(1, len(mapa[0]) - 1))
        if nova_estacao not in estacoes:
            estacoes.append(nova_estacao)
            custo, custo_total_deslocacao, total_familias = calcular_custo(mapa, estacoes)
            custo_medio = custo_total_deslocacao / total_familias
    return estacoes

def algoritmo_genetico(mapa, max_estacoes = 4):
    def gera_individuo():
        # Gera um indivíduo com 1 a 3 estações iniciais aleatórias, evitando as bordas
        return [(random.randint(1, len(mapa) - 2), random.randint(1, len(mapa[0]) - 2)) for _ in
                range(random.randint(1, 3))]

    def mutacao(individuo):
        # Aplica mutação no indivíduo
        if len(individuo) > 1 and random.random() < 0.5:
            individuo.pop(random.randint(0, len(individuo) - 1))
        elif random.random() < 0.5:
            novo_x = random.randint(1, len(mapa) - 2)
            novo_y = random.randint(1, len(mapa[0]) - 2)
            nova_estacao = (novo_x, novo_y)
            if nova_estacao not in individuo:
                individuo.append(nova_estacao)
        return individuo

    melhor_resultado = None
    melhor_custo = float('inf')

    for tentativa in range(20):  # Executa 10 iterações do algoritmo
        avaliacoes = 0
        geracoes = 0
        start_time = time.time()

        # Inicializa a população com 10 indivíduos
        populacao = [gera_individuo() for _ in range(10)]
        for _ in range(100):  # Número de gerações
            geracoes += 1
            nova_populacao = []
            for individuo in populacao:
                individuo = verifica_e_ajusta_estacoes(mapa, individuo, max_estacoes)
                nova_populacao.append(individuo)
                avaliacoes += 1  # Incrementa a contagem de avaliações
            populacao = sorted(nova_populacao, key=lambda ind: calcular_custo(mapa, ind)[0])

            # Cruzamento e mutação
            while len(nova_populacao) < len(populacao):
                pai1, pai2 = random.sample(populacao[:5], 2)  # Seleciona dois pais para cruzamento
                ponto_corte = random.randint(1, len(pai1) - 1)
                filho = pai1[:ponto_corte] + pai2[ponto_corte:]  # Combinação dos pais
                filho = mutacao(filho)  # Aplica mutação
                filho = verifica_e_ajusta_estacoes(mapa, filho, max_estacoes)  # Verifica e ajusta
                nova_populacao.append(filho)
            populacao = nova_populacao

        # Avalia o melhor indivíduo desta execução
        custo, custo_total_deslocacao, total_familias = calcular_custo(mapa, populacao[0])
        elapsed_time = time.time() - start_time

        # Guarda o melhor resultado geral
        if custo < melhor_custo:
            melhor_custo = custo
            melhor_resultado = (custo, elapsed_time, geracoes, avaliacoes, populacao[0])

    return melhor_resultado