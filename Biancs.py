### Estatística ###

import math as mt

def estatisticas_preco_frota(inventario):
    """
    Calcula o preço/dia médio, mínimo, máximo e desvio padrão da frota.
    Devolve um tuplo: (media, minimo, maximo, desvio_padrao).
    """
    total_carros = len(inventario)
    if total_carros == 0:
        return (0.0, 0.0, 0.0, 0.0)

    soma = 0.0
    minimo = -1.0
    maximo = -1.0

    # 1.º ciclo: calcular soma, mínimo e máximo manualmente
    for matricula in inventario:
        preco = inventario[matricula]["preco_dia"]
        soma = soma + preco

        if minimo == -1.0 or preco < minimo:
            minimo = preco
        if maximo == -1.0 or preco > maximo:
            maximo = preco

    media = soma / total_carros

    # 2.º ciclo: calcular a variância para o desvio padrão
    soma_diferencas_quadrado = 0.0
    for matricula in inventario:
        preco = inventario[matricula]["preco_dia"]
        diferenca = preco - media
        soma_diferencas_quadrado = soma_diferencas_quadrado + (diferenca ** 2)

    desvio_padrao = mt.sqrt(soma_diferencas_quadrado / total_carros)

    return (round(media, 2), round(minimo, 2), round(maximo, 2), round(desvio_padrao, 2))


def top_5_carros_mais_alugados(alugueres, inventario):
    """
    Conta quantas vezes cada carro foi alugado e devolve uma lista
    de tuplos [(matricula, marca, modelo, total_alugueres), ...] com o Top 5.
    """
    contagem = {}

    # Contar alugueres por matrícula usando um dicionário
    for id_aluguer in alugueres:
        mat = alugueres[id_aluguer]["matricula"]
        if mat in contagem:
            contagem[mat] = contagem[mat] + 1
        else:
            contagem[mat] = 1

    # Converter o dicionário numa lista de listas [total, matricula] para ordenar
    lista_ordenar = []
    for mat in contagem:
        lista_ordenar.append([contagem[mat], mat])

    # Ordenação manual (Bubble Sort) por ordem decrescente de alugueres
    n = len(lista_ordenar)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista_ordenar[j][0] < lista_ordenar[j + 1][0]:
                temp = lista_ordenar[j]
                lista_ordenar[j] = lista_ordenar[j + 1]
                lista_ordenar[j + 1] = temp

    # Extrair apenas os 5 primeiros e juntar informação do carro
    top_5 = []
    limite = 5
    if len(lista_ordenar) < 5:
        limite = len(lista_ordenar)

    for i in range(limite):
        qtd = lista_ordenar[i][0]
        mat = lista_ordenar[i][1]
        marca = inventario[mat]["marca"]
        modelo = inventario[mat]["modelo"]
        top_5.append((mat, marca, modelo, qtd))

    return top_5

### Gráfico ###

import matplotlib.pyplot as plt


def contar_por_campo(inventario, campo):
    """
    Função auxiliar que devolve um dicionário com a contagem de carros
    por um determinado campo (ex.: 'categoria' ou 'combustivel').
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
    dados = contar_por_campo(inventario, "categoria")
    categorias = list(dados.keys())
    quantidades = list(dados.values())

    plt.figure(figsize=(8, 5))
    plt.bar(categorias, quantidades, color="steelblue")
    plt.title("Número de Carros por Categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Quantidade de Veículos")
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.show()


def painel_resumo(inventario):
    """
    Cria uma figura com 4 gráficos (subplot 2x2) como painel-resumo da frota.
    """
    fig, axs = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle("Painel-Resumo da Frota Automóvel", fontsize=14, fontweight="bold")

    # 1. Barras: Carros por Categoria
    cats = contar_por_campo(inventario, "categoria")
    axs[0, 0].bar(list(cats.keys()), list(cats.values()), color="steelblue")
    axs[0, 0].set_title("Frota por Categoria")
    axs[0, 0].set_xlabel("Categoria")
    axs[0, 0].set_ylabel("N.º de Carros")

    # 2. Circular: Distribuição por Combustível
    combs = contar_por_campo(inventario, "combustivel")
    axs[0, 1].pie(list(combs.values()), labels=list(combs.keys()), autopct="%1.1f%%")
    axs[0, 1].set_title("Distribuição por Combustível")

    # Preparar listas para os gráficos numéricos
    precos = []
    anos = []
    kms = []
    for mat in inventario:
        precos.append(inventario[mat]["preco_dia"])
        anos.append(inventario[mat]["ano"])
        kms.append(inventario[mat]["km"])

    # 3. Histograma: Preço por dia
    axs[1, 0].hist(precos, bins=6, color="seagreen", edgecolor="black")
    axs[1, 0].set_title("Distribuição do Preço/Dia")
    axs[1, 0].set_xlabel("Preço/Dia (€)")
    axs[1, 0].set_ylabel("Frequência")

    # 4. Dispersão: Ano vs Quilómetros
    axs[1, 1].scatter(anos, kms, color="darkorange", alpha=0.7)
    axs[1, 1].set_title("Ano da Matrícula vs Quilómetros")
    axs[1, 1].set_xlabel("Ano")
    axs[1, 1].set_ylabel("Quilómetros (km)")

    plt.tight_layout()
    plt.show()