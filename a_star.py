import heapq
import time

# Heurística: Distância de Manhattan para a estação mais próxima
def heuristica(estacoes, x, y):
    # Usar distância de Chebyshev para permitir movimento diagonal
    return min(max(abs(x - sx), abs(y - sy)) for sx, sy in estacoes) if estacoes else float('inf')
def calcular_custo(estacoes, mapa):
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
    return custo_formula, custo_medio

# Implementação do algoritmo A*
def a_star(mapa, N, M, max_estacoes=4):
    start_time = time.time()
    fronteira = []
    custo_inicial, _ = calcular_custo([], mapa)
    initial_heuristic = heuristica([], N // 2, M // 2)  # Heurística inicial para o centro do mapa
    heapq.heappush(fronteira, (custo_inicial + initial_heuristic, custo_inicial, [], 0, 0))

    melhor_custo = float('inf')
    melhor_solucao = None
    avaliacoes = 0  # Contador de avaliações
    geracoes = 0  # Contador de gerações

    # Aplicar limites de 100000 avaliações ou 60 segundos
    while fronteira and (avaliacoes <= 110000 and time.time() - start_time <= 60):
        if not fronteira:
            break
        #remover o nó com menos custo
        _, current_cost, estacoes, _, estacoes_usadas = heapq.heappop(fronteira)
        geracoes += 1  # Incrementa ao extrair cada nó

        # Expansão de novas estações até o limite máximo permitido
        if estacoes_usadas < max_estacoes:
            # Explorar posições, menos as bordas
            for i in range(1, N - 1):
                for j in range(1, M - 1):
                    # verificar se já existe uma estação na posição atual, para o caso de mais do que 1 estação
                    if (i, j) not in estacoes:
                        novas_estacoes = estacoes + [(i, j)] # adicionar estação
                        novo_custo, custo_medio = calcular_custo(novas_estacoes, mapa)
                        avaliacoes += 1  # Incrementa uma avaliação
                        if novo_custo < melhor_custo:
                            # calcular nova heuristica para configuração atual
                            new_heuristic = heuristica(novas_estacoes, i, j)
                            heapq.heappush(fronteira, (
                            novo_custo + new_heuristic, novo_custo, novas_estacoes, avaliacoes, estacoes_usadas + 1))
                            avaliacoes += 1  # Incrementa uma avaliação
                            # verifica se o custo de B é inferior a 3
                            if custo_medio <= 3:
                                melhor_custo = novo_custo
                                melhor_solucao = novas_estacoes

    tempo = time.time() - start_time

    return melhor_custo, tempo, geracoes, avaliacoes, melhor_solucao




