 # a) Ler o texto todo de uma vez
with open('dados/frota_grupo_A.csv', 'r', encoding='utf-8') as ficheiro:
    conteudo = ficheiro.read()
    print('a)', conteudo)
#2. Funções de limpeza em validacoes.py
#Estas funções garantem a limpeza e normalização pedida no pré-processamento do inventário:
def dois_digitos(texto):
    return len(texto) == 2 and texto.isdigit()


def duas_letras_maiusculas(texto):
    return len(texto) == 2 and texto.isalpha() and texto.isupper()


def validar_matricula(matricula):
    limpa = matricula.strip().upper()
    valida = False
    if len(limpa) == 8 and limpa[2] == "-" and limpa[5] == "-":
        partes = limpa.split("-")
        if len(partes) == 3:
            p1 = partes[0]
            p2 = partes[1]
            p3 = partes[2]
            f1 = dois_digitos(p1) and dois_digitos(p2) and duas_letras_maiusculas(p3)
            f2 = dois_digitos(p1) and duas_letras_maiusculas(p2) and dois_digitos(p3)
            f3 = duas_letras_maiusculas(p1) and dois_digitos(p2) and duas_letras_maiusculas(p3)
            if f1 or f2 or f3:
                valida = True
    return valida


def validar_texto_nao_vazio(texto):
    return len(texto.strip()) > 0


def validar_inteiro_intervalo(texto, minimo, maximo):
    limpo = texto.strip()
    valido = False
    if limpo.isdigit():
        valor = int(limpo)
        if minimo <= valor <= maximo:
            valido = True
    return valido


def validar_inteiro_minimo(texto, minimo):
    limpo = texto.strip()
    valido = False
    if limpo.isdigit():
        valor = int(limpo)
        if valor >= minimo:
            valido = True
    return valido


def normalizar_categoria(categoria):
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
    carro_limpo = None
    if len(campos) == 9:
        matricula = campos[0].strip().upper()
        marca = campos[1].strip()
        modelo = campos[2].strip()
        ano_txt = campos[3].strip()
        categoria = normalizar_categoria(campos[4])
        combustivel = normalizar_combustivel(campos[5])
        lugares_txt = campos[6].strip()
        preco = normalizar_preco(campos[7])
        km_txt = campos[8].strip()

        if (
            validar_matricula(matricula)
            and validar_texto_nao_vazio(marca)
            and validar_texto_nao_vazio(modelo)
            and validar_inteiro_intervalo(ano_txt, 2000, 2026)
            and categoria is not None
            and combustivel is not None
            and validar_inteiro_intervalo(lugares_txt, 2, 9)
            and preco is not None
            and validar_inteiro_minimo(km_txt, 0)
        ):
            dados = {
                "marca": marca,
                "modelo": modelo,
                "ano": int(ano_txt),
                "categoria": categoria,
                "combustivel": combustivel,
                "lugares": int(lugares_txt),
                "preco_dia": preco,
                "km": int(km_txt),
            }
            carro_limpo = (matricula, dados)
    return carro_limpo
#3. Limpeza e gravação em ficheiros.py
#Ignora linhas vazias, remove inválidos e duplicados (mantendo a 1.ª ocorrência), grava inventario.csv separado por ; e mostra o resumo:

import csv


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
    vazia = True
    for campo in campos:
        if campo.strip() != "":
            vazia = False
    return vazia


def ler_inventario_csv(nome_ficheiro):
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


def processar_inventario(linhas_csv, ficheiro_destino="inventario.csv"):
    inventario = {}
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
            else:
                linhas_removidas += 1

    guardar_inventario_csv(ficheiro_destino, inventario)

    print("\n--- Resumo do inventário ---")
    print("Linhas lidas:", linhas_lidas)
    print("Carros válidos:", carros_validos)
    print("Linhas removidas:", linhas_removidas)

    return inventario

def mostra_menu():
    print("Menu principal do programa")
    print("\n===== GESTÃO DE ALUGUER DE AUTOMÓVEIS =====")
    print("1 - Gerir carros")
    print("2 - Gerir clientes")
    print("3 - Registar aluguer")
    print("4 - Registar devolução")
    print("0 - Sair")



def gerir_opcao1():
    # MOSTRAR SUBMENU DE GESTÃO DE CARROS
    mostra_submenu1()
  opcao = input("Escolha uma opção: ").strip().lower()

    while opcao in ("a", "b", "c", "d", "e", "f", "g", "h", "i"):
        if opcao == "a":
            print("Escolheu a opção de adicionar carro.")
        elif opcao == "b":
            print("Escolheu a opção de listar carros.")
        elif opcao == "c":
            print("Escolheu a opção de remover um carro.")
        elif opcao == "d":
            print("Escolheu a opção de atualizar informações de um carro.")
        elif opcao == "e":
            print("Escolheu a opção de pesquisar um carro.")
        elif opcao == "f":
            print("Escolheu a opção de listar carros disponíveis para aluguer.")
        elif opcao == "g":
            print("Escolheu a opção de listar carros alugados.")
        elif opcao == "h":
            print("Escolheu a opção de listar carros por categoria.")
        elif opcao == "i":
            print("Escolheu a opção de listar carros por marca.")

        # Voltar a mostrar o menu e pedir nova opção para evitar ciclo infinito
        mostra_submenu1()
        opcao = input("Escolha uma opção: ").strip().lower()

    print("A voltar ao menu principal...")

def mostra_submenu1():
    print("\n===== GESTÃO DE CARROS =====")
    print("a - Adicionar carro")
    print("b - Listar carros")
    print("c - Remover carro")
    print("d - Atualizar informações de um carro")
    print("e - Pesquisar carro")
    print("f - Listar carros disponíveis para aluguer")
    print("g - Listar carros alugados")
    print("h - Listar carros por categoria")
    print("i - Listar carros por marca")
    print("0 - Voltar ao menu principal")

# MOSTRAR GESTÃO DE CLIENTES
def gerir_opcao2(clientes):
    mostrar_menu2()
    opcao = input("Escolha uma opção: ").strip().lower()

    while opcao in ("a", "b", "c", "d", "e", "f"):
        if opcao == "a":
            nif = ""
            valido = False
            while not valido:
                nif = input("NIF (9 algarismos): ").strip()
                if validar_nif(nif, clientes):
                    valido = True
                else:
                    print("NIF inválido ou já existente.")

        elif opcao == "b":
            nome = ""
            valido = False
            while not valido:
                nome = input("Nome (pelo menos 2 palavras): ").strip()
                if validar_nome(nome):
                    valido = True
                else:
                    print("Nome inválido. Indique pelo menos duas palavras.")

        elif opcao == "c":
            data_nascimento = ""
            valido = False
            while not valido:
                data_nascimento = input("Data de nascimento (dd/mm/aaaa): ").strip()
                if validar_data_nascimento(data_nascimento):
                    valido = True
                else:
                    print("Data inválida ou cliente com menos de 18 anos.")

        elif opcao == "d":
            telefone = ""
            valido = False
            while not valido:
                telefone = input("Telefone (9 algarismos, começa por 2 ou 9): ").strip()
                if validar_telefone(telefone):
                    valido = True
                else:
                    print("Telefone inválido.")

        elif opcao == "e":
            email = ""
            valido = False
            while not valido:
                email = input("Email: ").strip()
                if validar_email(email):
                    valido = True
                else:
                    print("Email inválido.")

        elif opcao == "f":
            carta = ""
            valido = False
            while not valido:
                carta = input("Carta de condução (ex.: L-1234567): ").strip()
                if validar_carta(carta):
                    valido = True
                else:
                    print("Carta de condução inválida.")

        mostrar_menu2()
        opcao = input("Escolha uma opção: ").strip().lower()

    print("A voltar ao menu principal...")
            
def mostrar_menu2():
    print("\n--- SUBMENU CLIENTES ---")
    print("a - Inserir NIF (9 algarismos, único)")
    print("b - Inserir nome (pelo menos 2 palavras)")
    print("c - Inserir data de nascimento (dd/mm/aaaa, >= 18 anos)")
    print("d - Inserir telefone (9 algarismos, começa por 2 ou 9)")
    print("e - Inserir email (um '@' e '.' após '@')")
    print("f - Inserir carta de condução (1 maiúscula + '-' + 7 dígitos)")
    print("0 - Voltar ao menu principal")


def validar_nif(nif, clientes):
    """Verifica se o NIF tem 9 dígitos e não existe ainda no dicionário de clientes."""
    return nif.isdigit() and len(nif) == 9 and (nif not in clientes)
#Antes, clientes era uma lista, mas agora é um dicionário onde a chave é o NIF e o valor é outro dicionário com os dados do cliente. Portanto, para validar o NIF, basta verificar se ele já existe como chave no dicionário de clientes.


def validar_nome(nome):
    partes = nome.strip().split()
    valido = len(partes) >= 2
    i = 0
    while valido and i < len(partes):
        if not partes[i].isalpha():
            valido = False
        i = i + 1
    return valido


def e_bissexto(ano):
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)


def dias_no_mes(mes, ano):
    dias = 0
    if mes in (1, 3, 5, 7, 8, 10, 12):
        dias = 31
    elif mes in (4, 6, 9, 11):
        dias = 30
    elif mes == 2:
        if e_bissexto(ano):
            dias = 29
        else:
            dias = 28
    return dias


def validar_data_nascimento(data_str, ref_dia=17, ref_mes=12, ref_ano=2026):
    partes = data_str.strip().split("/")
    valido = (
        len(partes) == 3
        and partes[0].isdigit()
        and partes[1].isdigit()
        and partes[2].isdigit()
        and len(partes[0]) == 2
        and len(partes[1]) == 2
        and len(partes[2]) == 4
    )
    if valido:
        dia = int(partes[0])
        mes = int(partes[1])
        ano = int(partes[2])
        max_dias = dias_no_mes(mes, ano)
        valido = (1 <= mes <= 12) and (max_dias > 0) and (1 <= dia <= max_dias)
        if valido:
            idade = ref_ano - ano
            if (ref_mes, ref_dia) < (mes, dia):
                idade = idade - 1
            valido = idade >= 18
    return valido


def validar_telefone(telefone):
    t = telefone.strip()
    return t.isdigit() and len(t) == 9 and (t[0] == "2" or t[0] == "9")


def validar_email(email):
    e = email.strip()
    valido = e.count("@") == 1
    if valido:
        partes = e.split("@")
        dominio = partes[1]
        valido = (
            "." in dominio
            and not dominio.startswith(".")
            and not dominio.endswith(".")
        )
    return valido


def validar_carta(carta):
    c = carta.strip()
    return (
        len(c) == 9
        and c[1] == "-"
        and c[0].isalpha()
        and c[0].isupper()
        and c[2:].isdigit())

    




def mostrar_menu3():
    print("\n=== MENU 3: ALUGUERES ===")
    print("3 - Abrir submenu3")
    print("0 - Voltar")

# MOSTRAR GESTÃO DE ALUGUERES
def mostrar_submenu3():
    print("\n--- SUBMENU 3: ALUGUERES ---")
    print("a - Inserir aluguer novo")
    print("b - Calcular valor previsto")
    print("c - Calcular valor final")
    print("0 - Voltar ao menu3")


def gerir_submenu3(inventario, clientes, alugueres):
    """Gere o submenu de alugueres."""
    mostrar_submenu3()
    opcao = input("Escolha uma opção: ").strip().lower()

    while opcao in ("a", "b", "c"):
        if opcao == "a":
            # inserir um aluguer
            print("Inserir aluguer novo...")
        elif opcao == "b":
            # calcular valor previsto
            print("Calcular valor previsto...")
        elif opcao == "c":
            # calcular valor final
            print("Calcular valor final...")

        # Alinhado com o if/elif para executar em todas as opções
        mostrar_submenu3()
        opcao = input("Escolha uma opção: ").strip().lower()

    print("A voltar ao menu3...")
      
def programa():
    clientes=[]
    alugueres=[]
    inventario=[]
    mostra_menu()

    opcao = input("Escolha uma opção: ").strip()
    while opcao in ('1','2','3','4'): 
    
        if opcao == "1":
           gerir_opcao1()

        elif opcao == "2":
           gerir_opcao2(clientes)

        elif opcao == "3":
             gerir_submenu3(inventario,clientes,alugueres)

        elif opcao == "4":
            print("Escolheu a opção de registar uma devolução.")

        mostra_menu()
        opcao = input("Escolha uma opção: ").strip()

    print("Programa terminado.")

if __name__ == "__main__":
    programa()