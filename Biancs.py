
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






    #----------------------------Limpeza dos Dados---------------------------#
    def dois_digitos(texto):
    """Verifica se uma string tem exatamente 2 algarismos."""
    return len(texto) == 2 and texto.isdigit()


def duas_letras_maiusculas(texto):
    """Verifica se uma string tem exatamente 2 letras maiúsculas (A-Z)."""
    return (
        len(texto) == 2
        and "A" <= texto[0] <= "Z"
        and "A" <= texto[1] <= "Z"
    )


def validar_matricula(matricula):
    """Valida se a matrícula segue um dos formatos: 00-00-AA, 00-AA-00 ou AA-00-AA."""
    limpa = matricula.strip().upper()
    valida = False
    if len(limpa) == 8 and limpa[2] == "-" and limpa[5] == "-":
        partes = limpa.split("-")
        if len(partes) == 3:
            p1, p2, p3 = partes[0], partes[1], partes[2]
            f1 = dois_digitos(p1) and dois_digitos(p2) and duas_letras_maiusculas(p3)
            f2 = dois_digitos(p1) and duas_letras_maiusculas(p2) and dois_digitos(p3)
            f3 = duas_letras_maiusculas(p1) and dois_digitos(p2) and duas_letras_maiusculas(p3)
            if f1 or f2 or f3:
                valida = True
    return valida


def validar_texto_nao_vazio(texto):
    """Verifica se o texto não está vazio após remover espaços."""
    return len(texto.strip()) > 0


def validar_inteiro_intervalo(texto, minimo, maximo):
    """Verifica se o texto representa um inteiro dentro do intervalo [minimo, maximo]."""
    limpo = texto.strip()
    valido = False
    if limpo.isdigit():
        valor = int(limpo)
        if minimo <= valor <= maximo:
            valido = True
    return valido


def validar_inteiro_minimo(texto, minimo):
    """Verifica se o texto representa um inteiro maior ou igual a minimo."""
    limpo = texto.strip()
    valido = False
    if limpo.isdigit():
        valor = int(limpo)
        if valor >= minimo:
            valido = True
    return valido


def normalizar_categoria(categoria):
    """Normaliza a categoria para a grafia oficial ou devolve None se for inválida."""
    categorias = {
        "económico": "Económico",
        "economico": "Económico",
        "compacto": "Compacto",
        "familiar": "Familiar",
        "suv": "SUV",
        "luxo": "Luxo",
        "comercial": "Comercial",
    }
    chave = categoria.strip().lower()
    resultado = None
    if chave in categorias:
        resultado = categorias[chave]
    return resultado


def normalizar_combustivel(combustivel):
    """Normaliza o combustível para a grafia oficial ou devolve None se for inválido."""
    combustiveis = {
        "gasolina": "Gasolina",
        "gasóleo": "Gasóleo",
        "gasoleo": "Gasóleo",
        "híbrido": "Híbrido",
        "hibrido": "Híbrido",
        "elétrico": "Elétrico",
        "eletrico": "Elétrico",
    }
    chave = combustivel.strip().lower()
    resultado = None
    if chave in combustiveis:
        resultado = combustiveis[chave]
    return resultado


def normalizar_preco(texto_preco):
    """Converte vírgula em ponto e valida se o preço é um número real > 0."""
    limpo = texto_preco.strip().replace(",", ".")
    preco = None
    if len(limpo) > 0:
        partes = limpo.split(".")
        if len(partes) <= 2:
            digitos_ok = True
            for parte in partes:
                if not parte.isdigit():
                    digitos_ok = False
            if digitos_ok:
                valor = float(limpo)
                if valor > 0:
                    preco = valor
    return preco


def limpar_e_validar_carro(campos):
    """
    Limpa e valida uma linha do inventário (lista com 9 campos).
    Devolve um tuplo (matricula, dados_dict) se for válido, ou None caso contrário.
    """
    carro_limpo = None
    if len(campos) == 9:
        matricula = campos[0].strip().upper()
        marca = campos[1].strip()
        modelo = campos[2].strip()
        ano_txt = campos[3].strip()
        categoria = normalizar_categoria(campos[4])
        combustivel = normalizar_combustivel(campos[5])
        lugares_txt = campos[6].strip()



        import csv
from validacoes import limpar_e_validar_carro

CABECALHO_INVENTARIO = [
    "matricula",
    "marca",
    "modelo",
    "ano",
    "categoria",
    "combustivel",
    "lugares",
    "preco_dia",
    "km",
]


def linha_vazia(campos):
    """Verifica se todos os campos de uma linha do CSV estão vazios."""
    vazia = True
    for campo in campos:
        if campo.strip() != "":
            vazia = False
    return vazia


def ler_inventario_csv(nome_ficheiro):
    """Lê o ficheiro CSV (ignorando o cabeçalho) e devolve uma lista de listas."""
    linhas = []
    ficheiro = open(nome_ficheiro, "r", encoding="utf-8", newline="")
    leitor = csv.reader(ficheiro, delimiter=";")
    primeira_linha = True
    for linha in leitor:
        if primeira_linha:
            primeira_linha = False
        else:
            linhas.append(linha)
    ficheiro.close()
    return linhas


def guardar_inventario_csv(nome_ficheiro, inventario):
    """Guarda o dicionário do inventário no ficheiro CSV com separador ';'."""
    ficheiro = open(nome_ficheiro, "w", encoding="utf-8", newline="")
    escritor = csv.writer(ficheiro, delimiter=";")
    escritor.writerow(CABECALHO_INVENTARIO)
    for matricula, dados in inventario.items():
        linha = [
            matricula,
            dados["marca"],
            dados["modelo"],
            str(dados["ano"]),
            dados["categoria"],
            dados["combustivel"],
            str(dados["lugares"]),
            f"{dados['preco_dia']:.2f}",
            str(dados["km"]),
        ]
        escritor.writerow(linha)
    ficheiro.close()


def guardar_erros_txt(nome_ficheiro, lista_erros):
    """Grava as linhas inválidas ou duplicadas num ficheiro de texto."""
    ficheiro = open(nome_ficheiro, "w", encoding="utf-8")
    for erro in lista_erros:
        ficheiro.write(erro + "\n")
    ficheiro.close()


def processar_inventario(
    linhas_csv,
    ficheiro_destino="Dados/inventario.csv",
    ficheiro_erros="erros_inventario.txt",
):
    """
    Processa a lista de linhas do CSV original, filtra erros e duplicados,
    guarda inventario.csv e erros_inventario.txt, mostra o resumo e devolve o inventário.
    """
    inventario = {}
    erros = []
    linhas_lidas = 0
    carros_validos = 0
    linhas_removidas = 0

    for linha in linhas_csv:
        if not linha_vazia(linha):
            linhas_lidas += 1
            resultado = limpar_e_validar_carro(linha)
            if resultado is not None:
                matricula, dados = resultado
                if matricula not in inventario:
                    inventario[matricula] = dados
                    carros_validos += 1
                else:
                    linhas_removidas += 1
                    erros.append(f"Linha {linhas_lidas} (Duplicada): {';'.join(linha)}")
            else:
                linhas_removidas += 1
                erros.append(f"Linha {linhas_lidas} (Inválida): {';'.join(linha)}")

    guardar_inventario_csv(ficheiro_destino, inventario)
    guardar_erros_txt(ficheiro_erros, erros)

    print("\n--- Resumo do inventário ---")
    print("Linhas lidas:", linhas_lidas)
    print("Carros válidos:", carros_validos)
    print("Linhas removidas:", linhas_removidas)

    return inventario



from carregar_gravar import ler_inventario_csv, processar_inventario

linhas_brutas = ler_inventario_csv("Dados/frota_grupo_X.csv")
inventario = processar_inventario(linhas_brutas)