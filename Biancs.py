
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
    import csv  # Módulo nativo permitido para ler e escrever ficheiros CSV

# Dicionários usados para validar e normalizar os textos (independentemente de virem em maiúsculas ou minúsculas)
CATEGORIAS = {
    "economico": "Económico", "económico": "Económico",
    "compacto": "Compacto", "familiar": "Familiar",
    "suv": "SUV", "luxo": "Luxo", "comercial": "Comercial"
}

COMBUSTIVEIS = {
    "gasolina": "Gasolina", "gasoleo": "Gasóleo", "gasóleo": "Gasóleo",
    "hibrido": "Híbrido", "híbrido": "Híbrido",
    "eletrico": "Elétrico", "elétrico": "Elétrico"
}


def matricula_valida(mat):
    """
    Recebe uma matrícula (string) já em maiúsculas e sem espaços.
    Verifica se cumpre um dos 3 formatos portugueses: 00-00-AA, 00-AA-00 ou AA-00-AA.
    Devolve True se for válida, ou False caso contrário.
    """
    # Divide a matrícula pelos hífens. Ex: "12-AB-34" -> ["12", "AB", "34"]
    p = mat.split("-")

    # Tem de ter exatamente 3 partes e cada parte tem de ter exatamente 2 caracteres
    if len(p) != 3 or len(p[0]) != 2 or len(p[1]) != 2 or len(p[2]) != 2:
        return False

    # Verifica se corresponde a algum dos 3 padrões permitidos (0 = dígito, A = letra)
    return (
        (p[0].isdigit() and p[1].isdigit() and p[2].isalpha()) or  # Formato antigo: 00-00-AA
        (p[0].isdigit() and p[1].isalpha() and p[2].isdigit()) or  # Formato intermédio: 00-AA-00
        (p[0].isalpha() and p[1].isdigit() and p[2].isalpha())     # Formato atual: AA-00-AA
    )


def validar_linha(linha):
    """
    Recebe uma linha do CSV (lista de strings).
    Limpa espaços, formata os campos e valida todas as regras do enunciado.
    Devolve um dicionário com os dados do carro limpos, ou None se houver algum erro.
    """
    # 1. Verificar se a linha tem exatamente os 9 campos esperados
    if len(linha) != 9:
        return None

    # 2. Limpeza básica de cada campo (.strip() remove espaços no início e no fim)
    mat = linha[0].strip().upper()           # Matrícula sempre em maiúsculas
    marca = linha[1].strip()
    modelo = linha[2].strip()
    ano = linha[3].strip()
    cat = linha[4].strip().lower()           # Minúsculas para comparar com o dicionário CATEGORIAS
    comb = linha[5].strip().lower()          # Minúsculas para comparar com o dicionário COMBUSTIVEIS
    lug = linha[6].strip()
    preco = linha[7].strip().replace(",", ".")  # Troca vírgula decimal por ponto (ex: "35,50" -> "35.50")
    km = linha[8].strip()

    # 3. Validar o formato do preço antes de converter para float (evita erros sem usar try/except)
    partes_preco = preco.split(".")
    # É válido se for um número inteiro ("40") OU se tiver exatamente um ponto decimal com números dos dois lados ("35.50")
    preco_ok = (len(partes_preco) == 1 and partes_preco[0].isdigit()) or \
               (len(partes_preco) == 2 and partes_preco[0].isdigit() and partes_preco[1].isdigit())

    # 4. Verificar todas as regras de negócio de uma só vez
    if (matricula_valida(mat) and            # Formato da matrícula válido
        marca != "" and modelo != "" and     # Marca e modelo não podem estar vazios
        ano.isdigit() and 2000 <= int(ano) <= 2026 and  # Ano inteiro entre 2000 e 2026
        cat in CATEGORIAS and                # Categoria existe na lista permitida
        comb in COMBUSTIVEIS and             # Combustível existe na lista permitida
        lug.isdigit() and 2 <= int(lug) <= 9 and        # Lugares inteiro entre 2 e 9
        preco_ok and float(preco) > 0 and    # Preço numérico e maior que zero
        km.isdigit() and int(km) >= 0):      # Quilómetros inteiro maior ou igual a zero

        # Se tudo estiver correto, devolve o dicionário já com os tipos de dados convertidos (int/float)
        return {
            "matricula": mat,
            "marca": marca,
            "modelo": modelo,
            "ano": int(ano),
            "categoria": CATEGORIAS[cat],        # Guarda com a grafia oficial (ex: "SUV")
            "combustivel": COMBUSTIVEIS[comb],   # Guarda com a grafia oficial (ex: "Gasóleo")
            "lugares": int(lug),
            "preco_dia": float(preco),
            "km": int(km)
        }

    # Se alguma condição falhar, devolve None para sinalizar que a linha é inválida
    return None


def limpar_inventario(ficheiro_origem, ficheiro_destino, ficheiro_erros):
    """
    Lê o ficheiro CSV original com erros, filtra os carros válidos,
    guarda o inventário limpo em 'ficheiro_destino', regista os erros em 'ficheiro_erros'
    e devolve o dicionário principal do inventário (indexado pela matrícula).
    """
    inventario = {}  # Dicionário principal: {matricula: {dados_do_carro}}
    erros = []       # Lista para guardar as linhas rejeitadas
    lidas = 0        # Contador de linhas de dados analisadas
    removidas = 0    # Contador de linhas rejeitadas

    # Abre o ficheiro original apenas para leitura ("r")
    with open(ficheiro_origem, "r", encoding="utf-8") as f:
        leitor = csv.reader(f, delimiter=";")
        next(leitor, None)  # Ignora a 1.ª linha (cabeçalho dos campos)

        for linha in leitor:
            # Ignora linhas completamente em branco (verifica se pelo menos 1 campo tem texto)
            if len(linha) > 0 and any(campo.strip() != "" for campo in linha):
                lidas += 1
                carro = validar_linha(linha)

                # Só aceita se a linha for válida E a matrícula ainda não existir (evita duplicados)
                if carro is not None and carro["matricula"] not in inventario:
                    mat = carro.pop("matricula")  # Retira a matrícula de dentro do carro para usá-la como chave
                    inventario[mat] = carro
                else:
                    removidas += 1
                    erros.append(";".join(linha))  # Volta a juntar a linha com ';' para guardar no log de erros

    # Escreve todas as linhas inválidas no ficheiro erros_inventario.txt
    with open(ficheiro_erros, "w", encoding="utf-8") as f_err:
        for e in erros:
            f_err.write(e + "\n")

    # Cria e escreve o ficheiro inventario.csv limpo
    with open(ficheiro_destino, "w", encoding="utf-8", newline="") as f_out:
        escritor = csv.writer(f_out, delimiter=";")
        # Escreve a linha de cabeçalho
        escritor.writerow(["matricula", "marca", "modelo", "ano", "categoria", "combustivel", "lugares", "preco_dia", "km"])

        # Percorre o dicionário do inventário e escreve cada carro válido no CSV
        for mat, d in inventario.items():
            escritor.writerow([
                mat, d["marca"], d["modelo"], d["ano"],
                d["categoria"], d["combustivel"], d["lugares"],
                f"{d['preco_dia']:.2f}", d["km"]  # Formata o preço sempre com 2 casas decimais