
### Estatística ###

import math as mt

def estatisticas_preco_frota(inventario):
    """
    Calcula o preço/dia médio, mínimo, máximo e desvio padrão da frota.
    Devolve um tuplo: (media, minimo, maximo, desvio_padrao).
    """
    # Conta quantos carros existem no dicionário
    total_carros = len(inventario)
    
    # Proteção contra dicionário vazio: evita dividir por zero mais à frente (sem usar try/except)
    if total_carros == 0:
        return (0.0, 0.0, 0.0, 0.0)

    # Inicializa variáveis acumuladoras (-1.0 funciona como bandeira porque preços válidos são > 0)
    soma = 0.0
    minimo = -1.0
    maximo = -1.0

    # 1.º ciclo: percorre as matrículas para calcular soma, mínimo e máximo manualmente (sem sum/min/max)
    for matricula in inventario:
        preco = inventario[matricula]["preco_dia"]
        soma = soma + preco

        # Se for o 1.º carro (minimo == -1.0) ou encontrar um preço menor, atualiza o mínimo
        if minimo == -1.0 or preco < minimo:
            minimo = preco
        # Se for o 1.º carro (maximo == -1.0) ou encontrar um preço maior, atualiza o máximo
        if maximo == -1.0 or preco > maximo:
            maximo = preco

    # Calcula a média aritmética
    media = soma / total_carros

    # 2.º ciclo: necessário porque o desvio padrão exige subtrair a média já calculada a cada preço
    soma_diferencas_quadrado = 0.0
    for matricula in inventario:
        preco = inventario[matricula]["preco_dia"]
        diferenca = preco - media
        soma_diferencas_quadrado = soma_diferencas_quadrado + (diferenca ** 2)

    # Calcula a variância (divisão pelo total) e aplica a raiz quadrada para obter o desvio padrão
    desvio_padrao = mt.sqrt(soma_diferencas_quadrado / total_carros)

    # Devolve os 4 resultados arredondados a 2 casas decimais dentro de um tuplo
    return (round(media, 2), round(minimo, 2), round(maximo, 2), round(desvio_padrao, 2))


def top_5_carros_mais_alugados(alugueres, inventario):
    """
    Conta quantas vezes cada carro foi alugado e devolve uma lista
    de tuplos [(matricula, marca, modelo, total_alugueres), ...] com o Top 5.
    """
    # Dicionário auxiliar para contar ocorrências: {matricula: quantidade}
    contagem = {}

    for id_aluguer in alugueres:
        mat = alugueres[id_aluguer]["matricula"]
        # Se a matrícula já existe no dicionário, incrementa; senão, começa a 1
        if mat in contagem:
            contagem[mat] = contagem[mat] + 1
        else:
            contagem[mat] = 1

    # Converte o dicionário numa lista de listas [quantidade, matricula] para poder ordenar
    lista_ordenar = []
    for mat in contagem:
        lista_ordenar.append([contagem[mat], mat])

    # Ordenação manual (Bubble Sort) por ordem decrescente (do maior para o menor)
    n = len(lista_ordenar)
    for i in range(n):
        for j in range(0, n - i - 1):
            # Compara as quantidades (índice 0); se a da esquerda for menor, troca as posições
            if lista_ordenar[j][0] < lista_ordenar[j + 1][0]:
                temp = lista_ordenar[j]
                lista_ordenar[j] = lista_ordenar[j + 1]
                lista_ordenar[j + 1] = temp

    # Garante que não dá erro de índice (IndexError) se existirem menos de 5 carros alugados
    top_5 = []
    limite = 5
    if len(lista_ordenar) < 5:
        limite = len(lista_ordenar)

    # Extrai apenas os primeiros elementos (até ao limite) e junta marca/modelo do inventário
    for i in range(limite):
        qtd = lista_ordenar[i][0]
        mat = lista_ordenar[i][1]
        marca = inventario[mat]["marca"]
        modelo = inventario[mat]["modelo"]
        top_5.append((mat, marca, modelo, qtd))

    return top_5

### Gráficos ###

import matplotlib.pyplot as plt


def contar_por_campo(inventario, campo):
    """
    Função auxiliar reutilizável que devolve um dicionário com a contagem de carros
    por um determinado campo (ex.: 'categoria' ou 'combustivel'), evitando repetir código.
    """
    contagens = {}
    for matricula in inventario:
        valor = inventario[matricula][campo]
        if valor in contagens:
            contagens[valor] = contagens[valor] + 1
        else:
            contagens[valor] = 1
    return contagens


def grafico_barras_categoria(inventario):
    """Gera e mostra o gráfico de barras com o n.º de carros por categoria."""
    # Obtém o dicionário de contagens e separa chaves (eixo X) e valores (eixo Y) em listas
    dados = contar_por_campo(inventario, "categoria")
    categorias = list(dados.keys())
    quantidades = list(dados.values())

    # Cria a figura, desenha as barras e configura título e etiquetas obrigatórias dos eixos
    plt.figure(figsize=(8, 5))
    plt.bar(categorias, quantidades, color="steelblue")
    plt.title("Número de Carros por Categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Quantidade de Veículos")
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    
    # Ajusta as margens automaticamente para o texto não ficar cortado e exibe o gráfico
    plt.tight_layout()
    plt.show()


def painel_resumo(inventario):
    """
    Cria uma figura com 4 gráficos (subplot 2x2) como painel-resumo da frota.
    """
    # Cria uma janela única dividida numa grelha de 2 linhas por 2 colunas (matriz axs)
    fig, axs = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle("Painel-Resumo da Frota Automóvel", fontsize=14, fontweight="bold")

    # 1. Quadrante superior esquerdo [0, 0] -> Gráfico de Barras
    cats = contar_por_campo(inventario, "categoria")
    axs[0, 0].bar(list(cats.keys()), list(cats.values()), color="steelblue")
    axs[0, 0].set_title("Frota por Categoria")
    axs[0, 0].set_xlabel("Categoria")
    axs[0, 0].set_ylabel("N.º de Carros")

    # 2. Quadrante superior direito [0, 1] -> Gráfico Circular (autopct mostra % com 1 casa decimal)
    combs = contar_por_campo(inventario, "combustivel")
    axs[0, 1].pie(list(combs.values()), labels=list(combs.keys()), autopct="%1.1f%%")
    axs[0, 1].set_title("Distribuição por Combustível")

    # Prepara listas paralelas para os gráficos numéricos (histograma e dispersão)
    precos = []
    anos = []
    kms = []
    for mat in inventario:
        precos.append(inventario[mat]["preco_dia"])
        anos.append(inventario[mat]["ano"])
        kms.append(inventario[mat]["km"])

    # 3. Quadrante inferior esquerdo [1, 0] -> Histograma (agrupa preços em 6 intervalos/bins)
    axs[1, 0].hist(precos, bins=6, color="seagreen", edgecolor="black")
    axs[1, 0].set_title("Distribuição do Preço/Dia")
    axs[1, 0].set_xlabel("Preço/Dia (€)")
    axs[1, 0].set_ylabel("Frequência")

    # 4. Quadrante inferior direito [1, 1] -> Gráfico de Dispersão (cruza Ano no X com Km no Y)
    axs[1, 1].scatter(anos, kms, color="darkorange", alpha=0.7)
    axs[1, 1].set_title("Ano da Matrícula vs Quilómetros")
    axs[1, 1].set_xlabel("Ano")
    axs[1, 1].set_ylabel("Quilómetros (km)")

    # Ajusta o espaçamento entre os 4 sub-gráficos e mostra o painel completo
    plt.tight_layout()
    plt.show()