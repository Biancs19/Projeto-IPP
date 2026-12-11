
### Estatística ###

import math as mt

def estatisticas_preco_frota(inventario):
    """
    Calcula o preço/dia médio, mínimo, máximo e desvio padrão da frota.
    Devolve um tuplo com os 4 valores: (media, minimo, maximo, desvio_padrao).
    """
    # 1. VERIFICAÇÃO DE SEGURANÇA:
    # Como não podemos usar try/except, verificamos se existem carros antes de dividir.
    # Se o dicionário estiver vazio, devolvemos zeros para evitar o erro de divisão por zero.
    total_carros = len(inventario)
    if total_carros == 0:
        return (0.0, 0.0, 0.0, 0.0)

    # 2. PREPARAÇÃO DAS VARIÁVEIS:
    # Usamos -1.0 no mínimo e máximo como "sinal" de que ainda não vimos nenhum carro
    # (porque todos os preços válidos são maiores que 0).
    soma = 0.0
    minimo = -1.0
    maximo = -1.0

    # 3. PRIMEIRO CICLO (SOMA, MÍNIMO E MÁXIMO):
    # Como o enunciado proíbe sum(), min() e max(), fazemos tudo à mão num ciclo for.
    # Ao percorrer 'inventario', a variável 'matricula' recebe cada chave do dicionário.
    for matricula in inventario:
        preco = inventario[matricula]["preco_dia"]
        soma = soma + preco

        # Se for o primeiro carro (minimo == -1.0) ou se encontrarmos um preço mais baixo, atualizamos
        if minimo == -1.0 or preco < minimo:
            minimo = preco

        # Se for o primeiro carro (maximo == -1.0) ou se encontrarmos um preço mais alto, atualizamos
        if maximo == -1.0 or preco > maximo:
            maximo = preco

    # Calculamos a média dividindo a soma pelo número total de carros
    media = soma / total_carros

    # 4. SEGUNDO CICLO (DESVIO PADRÃO):
    # O desvio padrão mede o quanto os preços fogem à média.
    # Como precisávamos primeiro de saber a média, temos de percorrer os carros uma segunda vez.
    soma_quadrados = 0.0
    for matricula in inventario:
        preco = inventario[matricula]["preco_dia"]
        # Subtraímos a média ao preço e elevamos ao quadrado (**)
        soma_quadrados = soma_quadrados + ((preco - media) ** 2)

    # Dividimos a soma pelo total de carros (variância) e tiramos a raiz quadrada (math.sqrt)
    desvio_padrao = mt.sqrt(soma_quadrados / total_carros)

    # 5. RESULTADO FINAL:
    # Devolvemos os 4 valores arredondados a 2 casas decimais dentro de um tuplo
    return (round(media, 2), round(minimo, 2), round(maximo, 2), round(desvio_padrao, 2))


def top_5_carros_mais_alugados(alugueres):
    """
    Conta quantas vezes cada carro foi alugado e devolve uma lista com os 5 mais alugados,
    no formato [(matricula, total), ...].
    """
    # 1. CONTAGEM POR MATRÍCULA:
    # Criamos um dicionário vazio onde a chave é a matrícula e o valor é o n.º de alugueres.
    contagem = {}

    for id_aluguer in alugueres:
        mat = alugueres[id_aluguer]["matricula"]
        # Se a matrícula já apareceu antes, somamos 1; se é a primeira vez, começamos em 1
        if mat in contagem:
            contagem[mat] = contagem[mat] + 1
        else:
            contagem[mat] = 1

    # 2. PASSAR PARA LISTA PARA PODER ORDENAR:
    # Como os dicionários não se ordenam facilmente por valor, criamos uma lista de listas.
    # Colocamos a quantidade primeiro [total, matricula] para facilitar a comparação.
    lista_ordenar = []
    for mat in contagem:
        lista_ordenar.append([contagem[mat], mat])

    # 3. ORDENAÇÃO MANUAL (BUBBLE SORT):
    # Compara pares vizinhos na lista e troca-os de lugar se o da esquerda for menor que o da direita.
    # No final, os carros com mais alugueres ficam no topo da lista (ordem decrescente).
    n = len(lista_ordenar)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista_ordenar[j][0] < lista_ordenar[j + 1][0]:
                temp = lista_ordenar[j]
                lista_ordenar[j] = lista_ordenar[j + 1]
                lista_ordenar[j + 1] = temp

    # 4. EXTRAIR APENAS OS 5 PRIMEIROS:
    # Se existirem menos de 5 carros alugados no sistema, ajustamos o limite para não dar erro de índice.
    top_5 = []
    limite = 5
    if len(lista_ordenar) < 5:
        limite = len(lista_ordenar)

    # Guardamos na lista final como tuplos (matricula, total)
    for i in range(limite):
        top_5.append((lista_ordenar[i][1], lista_ordenar[i][0]))

    return top_5


### Gráficos ###

import matplotlib.pyplot as plt

def contar_por_campo(inventario, campo):
    """
    Função auxiliar reutilizável: conta quantos carros existem para cada valor
    de um campo (ex.: 'categoria' ou 'combustivel'). Evita repetir código.
    """
    contagens = {}
    for matricula in inventario:
        # Vai buscar o valor do campo pedido (ex.: "SUV" ou "Gasolina")
        valor = inventario[matricula][campo]
        if valor in contagens:
            contagens[valor] = contagens[valor] + 1
        else:
            contagens[valor] = 1
    return contagens


def grafico_barras_categoria(inventario):
    """Gera e mostra o gráfico de barras com o n.º de carros por categoria."""
    # Obtém o dicionário com as contagens (ex.: {"SUV": 4, "Compacto": 6})
    dados = contar_por_campo(inventario, "categoria")
    
    # O matplotlib precisa de listas separadas para o eixo X (nomes) e eixo Y (números)
    categorias = list(dados.keys())
    quantidades = list(dados.values())

    plt.figure()  # Abre uma nova janela para o gráfico
    plt.bar(categorias, quantidades)  # Desenha as barras
    plt.title("Número de Carros por Categoria")  # Título obrigatório
    plt.xlabel("Categoria")  # Nome do eixo horizontal (obrigatório)
    plt.ylabel("N.º de Carros")  # Nome do eixo vertical (obrigatório)
    plt.show()  # Mostra o gráfico no ecrã


def painel_resumo(inventario):
    """
    Cria uma única janela dividida em 4 zonas (grelha 2x2) com 4 gráficos diferentes.
    """
    # plt.subplots(2, 2) cria a janela ('fig') e uma matriz 2x2 ('axs') para colocar cada gráfico
    fig, axs = plt.subplots(2, 2)
    fig.suptitle("Painel-Resumo da Frota")  # Título geral da janela

    # --- GRÁFICO 1: Canto superior esquerdo [linha 0, coluna 0] ---
    cats = contar_por_campo(inventario, "categoria")
    axs[0, 0].bar(list(cats.keys()), list(cats.values()))
    axs[0, 0].set_title("Carros por Categoria")  # Nos subplots usa-se .set_title() em vez de plt.title()
    axs[0, 0].set_xlabel("Categoria")
    axs[0, 0].set_ylabel("N.º de Carros")

    # --- GRÁFICO 2: Canto superior direito [linha 0, coluna 1] ---
    combs = contar_por_campo(inventario, "combustivel")
    # autopct="%1.1f%%" calcula e escreve automaticamente as percentagens nas fatias
    axs[0, 1].pie(list(combs.values()), labels=list(combs.keys()), autopct="%1.1f%%")
    axs[0, 1].set_title("Frota por Combustível")

    # Recolhemos os valores numéricos dos carros para os dois últimos gráficos
    precos = []
    anos = []
    kms = []
    for mat in inventario:
        precos.append(inventario[mat]["preco_dia"])
        anos.append(inventario[mat]["ano"])
        kms.append(inventario[mat]["km"])

    # --- GRÁFICO 3: Canto inferior esquerdo [linha 1, coluna 0] ---
    # Histograma: agrupa os preços por intervalos para mostrar quais os preços mais comuns
    axs[1, 0].hist(precos)
    axs[1, 0].set_title("Histograma do Preço/Dia")
    axs[1, 0].set_xlabel("Preço/Dia (€)")
    axs[1, 0].set_ylabel("Frequência")

    # --- GRÁFICO 4: Canto inferior direito [linha 1, coluna 1] ---
    # Dispersão (scatter): coloca um ponto por cada carro cruzando o Ano (X) com os Km (Y)
    axs[1, 1].scatter(anos, kms)
    axs[1, 1].set_title("Ano em função dos Km")
    axs[1, 1].set_xlabel("Ano")
    axs[1, 1].set_ylabel("Km")

    # Ajusta os espaços entre os 4 gráficos para os textos não ficarem uns por cima dos outros
    plt.tight_layout()
    plt.show()