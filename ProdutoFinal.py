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








# ============================================================
# ELEMENTO 2 - FUNCOES DE DATAS
# Acrescentar ao ficheiro validacoes.py
# ============================================================

from Graciana import dias_no_mes, e_bissexto


def data_valida(data_str):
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
        valido = (ano >= 1) and (1 <= mes <= 12) and (1 <= dia <= max_dias)

    return valido


def data_valida(data_str):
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

        dias_mes = dias_no_mes(mes, ano)

        valido = (
            ano >= 1
            and 1 <= mes <= 12
            and dias_mes > 0
            and 1 <= dia <= dias_mes
        )

    return valido



def numero_dia_ano(data_str):
    numero = None

    if data_valida(data_str):
        partes = data_str.strip().split("/")
        dia = int(partes[0])
        mes = int(partes[1])
        ano = int(partes[2])

        numero = dia
        mes_atual = 1

        while mes_atual < mes:
            numero = numero + dias_no_mes(mes_atual, ano)
            mes_atual = mes_atual + 1

    return numero


def dias_desde_inicio_ano(data_str):
    total_dias = None

    if data_valida(data_str):
        partes = data_str.strip().split("/")
        ano = int(partes[2])

        total_dias = numero_dia_ano(data_str)
        ano_atual = 1

        while ano_atual < ano:
            if e_bissexto(ano_atual):
                total_dias = total_dias + 366
            else:
                total_dias = total_dias + 365

            ano_atual = ano_atual + 1

    return total_dias

def dias_desde_2000(data_str):
    """Converte uma data (dd/mm/aaaa) no número de dias decorridos desde 01/01/2000."""
    total_dias = None
    if data_valida(data_str):
        partes = data_str.strip().split("/")
        ano = int(partes[2])

        if ano >= 2000:
            total_dias = numero_dia_ano(data_str) - 1  # 01/01/2000 = 0 dias
            ano_atual = 2000
            while ano_atual < ano:
                if e_bissexto(ano_atual):
                    total_dias = total_dias + 366
                else:
                    total_dias = total_dias + 365
                ano_atual = ano_atual + 1
    return total_dias


def diferenca_dias(data_inicio, data_fim):
    """Calcula a diferença em dias entre duas datas (data_fim - data_inicio)."""
    diferenca = None
    d_ini = dias_desde_2000(data_inicio)
    d_fim = dias_desde_2000(data_fim)
    if d_ini is not None and d_fim is not None:
        diferenca = d_fim - d_ini
    return diferenca


def idade_em_anos(data_nascimento, ref_dia, ref_mes, ref_ano):
    idade = None

    if data_valida(data_nascimento):
        partes = data_nascimento.strip().split("/")

        dia_nascimento = int(partes[0])
        mes_nascimento = int(partes[1])
        ano_nascimento = int(partes[2])

        idade = ref_ano - ano_nascimento

        if (ref_mes, ref_dia) < (mes_nascimento, dia_nascimento):
            idade = idade - 1

    return idade









# ============================================================
# ELEMENTO 3 - alugueres.py
# CRUD de alugueres, regras de negócio, talão e listagens.
#
# Regras:
#   - desconto de 10% se o aluguer previsto for >= 7 dias
#   - dias de atraso cobrados a 150% do preço diário (sem desconto)
#   - IVA a 23% sobre o subtotal
#   - na devolução, o km do carro é atualizado
#
# Estruturas (dicionários):
#   inventario[matricula] = {marca, modelo, ano, categoria, combustivel, lugares, preco_dia, km}
#   clientes[nif]         = {nome, data_nascimento, telefone, email, carta}
#   alugueres[id]         = {id, matricula, nif, data_inicio, data_fim, data_devolucao,
#                            km_inicio, km_fim, valor, estado ("Ativo"/"Concluído")}
# ============================================================

from datas import data_valida, diferenca_dias, idade_em_anos

DESCONTO = 0.10
DIAS_PARA_DESCONTO = 7
TAXA_ATRASO = 1.5
IVA = 0.23


def carro_alugado(matricula, alugueres):
    """Indica se existe um aluguer ativo para a matrícula."""
    alugado = False
    for aluguer in alugueres.values():
        if aluguer["matricula"] == matricula and aluguer["estado"] == "Ativo":
            alugado = True
    return alugado


def pedir_campo(mensagem, validar):
    """Pede novamente o valor até este passar a função de validação."""
    valor = input(mensagem).strip()
    while not validar(valor):
        print("Valor inválido.")
        valor = input(mensagem).strip()
    return valor


def pedir_data(mensagem):
    """Pede uma data válida no formato dd/mm/aaaa."""
    return pedir_campo(mensagem, data_valida)


def pedir_id_aluguer(alugueres):
    """Pede o ID de um aluguer e devolve o ID (int) se existir, ou -1 caso contrário."""
    texto = input("ID do aluguer: ").strip()
    id_encontrado = -1
    if texto.isdigit():
        id_num = int(texto)
        if id_num in alugueres:
            id_encontrado = id_num
    return id_encontrado


def proximo_id(alugueres):
    """Devolve o próximo ID sequencial para o dicionário de alugueres."""
    maior = 0
    for id_aluguer in alugueres:
        if id_aluguer > maior:
            maior = id_aluguer
    return maior + 1


# ------------------------------------------------------------
# REGRAS DE NEGÓCIO
# ------------------------------------------------------------
def calcular_valores(preco_dia, dias_previstos, dias_atraso):
    """Calcula base, desconto, atraso, subtotal, IVA e total de um aluguer."""
    base = preco_dia * dias_previstos

    desconto = 0.0
    if dias_previstos >= DIAS_PARA_DESCONTO:
        desconto = base * DESCONTO

    atraso = 0.0
    if dias_atraso > 0:
        atraso = preco_dia * TAXA_ATRASO * dias_atraso

    subtotal = base - desconto + atraso
    iva = subtotal * IVA
    total = subtotal + iva

    return {
        "base": base,
        "desconto": desconto,
        "atraso": atraso,
        "subtotal": subtotal,
        "iva": iva,
        "total": total,
    }


# ------------------------------------------------------------
# TALÃO
# ------------------------------------------------------------
def imprimir_talao(aluguer, cliente, carro, valores, dias_previstos, dias_atraso):
    """Imprime o talão formatado de conclusão do aluguer."""
    largura = 46
    print()
    print("=" * largura)
    print(f"{'TALÃO DE ALUGUER Nº ' + str(aluguer['id']):^{largura}}")
    print("=" * largura)
    print(f"{'Cliente:':<16}{cliente['nome']}")
    print(f"{'NIF:':<16}{aluguer['nif']}")
    print(f"{'Carro:':<16}{carro['marca']} {carro['modelo']}")
    print(f"{'Matrícula:':<16}{aluguer['matricula']}")
    print(f"{'Início:':<16}{aluguer['data_inicio']}")
    print(f"{'Fim previsto:':<16}{aluguer['data_fim']}")
    print(f"{'Devolução:':<16}{aluguer['data_devolucao']}")
    print(f"{'Km início:':<16}{aluguer['km_inicio']}")
    print(f"{'Km fim:':<16}{aluguer['km_fim']}")
    print(f"{'Km percorridos:':<16}{aluguer['km_fim'] - aluguer['km_inicio']}")
    print("-" * largura)
    print(f"{str(dias_previstos) + ' dia(s) x ' + format(carro['preco_dia'], '.2f'):<30}"
          f"{valores['base']:>12.2f} €")
    if valores["desconto"] > 0:
        print(f"{'Desconto (10%):':<30}{-valores['desconto']:>12.2f} €")
    if dias_atraso > 0:
        print(f"{str(dias_atraso) + ' dia(s) atraso (150%):':<30}"
              f"{valores['atraso']:>12.2f} €")
    print("-" * largura)
    print(f"{'Subtotal:':<30}{valores['subtotal']:>12.2f} €")
    print(f"{'IVA (23%):':<30}{valores['iva']:>12.2f} €")
    print(f"{'TOTAL A PAGAR:':<30}{valores['total']:>12.2f} €")
    print("=" * largura)


# ------------------------------------------------------------
# a) INSERIR ALUGUER
# ------------------------------------------------------------
def inserir_aluguer(inventario, clientes, alugueres):
    """Regista um novo aluguer no dicionário 'alugueres' (indexado por ID)."""
    matricula = input("Matrícula do carro: ").strip().upper()

    if matricula not in inventario:
        print("Carro não encontrado.")
    elif carro_alugado(matricula, alugueres):
        print("Esse carro já está alugado.")
    else:
        nif = input("NIF do cliente: ").strip()
        if nif not in clientes:
            print("Cliente não encontrado.")
        else:
            data_inicio = pedir_data("Data de início (dd/mm/aaaa): ")

            partes_ini = data_inicio.split("/")
            idade = idade_em_anos(
                clientes[nif]["data_nascimento"],
                int(partes_ini[0]),
                int(partes_ini[1]),
                int(partes_ini[2]),
            )

            if idade < 18:
                print(f"Aluguer recusado: o cliente tem {idade} anos na data de início.")
            else:
                data_fim = pedir_data("Data de fim prevista (dd/mm/aaaa): ")
                while diferenca_dias(data_inicio, data_fim) < 0:
                    print("A data de fim tem de ser igual ou posterior à data de início.")
                    data_fim = pedir_data("Data de fim prevista (dd/mm/aaaa): ")

                dias = diferenca_dias(data_inicio, data_fim)
                if dias == 0:
                    dias = 1

                valores = calcular_valores(inventario[matricula]["preco_dia"], dias, 0)

                print(f"\nDuração prevista: {dias} dia(s)")
                print(f"Valor previsto (com IVA): {valores['total']:.2f} €")
                confirmar = input("Confirmar aluguer? (s/n): ").strip().lower()

                if confirmar == "s":
                    novo_id = proximo_id(alugueres)
                    alugueres[novo_id] = {
                        "id": novo_id,
                        "matricula": matricula,
                        "nif": nif,
                        "data_inicio": data_inicio,
                        "data_fim": data_fim,
                        "data_devolucao": "",
                        "km_inicio": inventario[matricula]["km"],
                        "km_fim": "",
                        "valor": round(valores["total"], 2),
                        "estado": "Ativo",
                    }
                    print(f"Aluguer n.º {novo_id} registado com sucesso.")
                else:
                    print("Aluguer cancelado.")


# ------------------------------------------------------------
# b) CALCULAR VALOR PREVISTO
# ------------------------------------------------------------
def calcular_valor_previsto(inventario, alugueres):
    """Mostra os detalhes do valor previsto para um aluguer existente."""
    id_aluguer = pedir_id_aluguer(alugueres)

    if id_aluguer == -1:
        print("Aluguer não encontrado.")
    else:
        a = alugueres[id_aluguer]
        dias = diferenca_dias(a["data_inicio"], a["data_fim"])
        if dias == 0:
            dias = 1
        v = calcular_valores(inventario[a["matricula"]]["preco_dia"], dias, 0)

        print(f"\nAluguer {a['id']} - {a['matricula']} ({dias} dia(s))")
        print(f"{'Base:':<16}{v['base']:>10.2f} €")
        print(f"{'Desconto:':<16}{-v['desconto']:>10.2f} €")
        print(f"{'IVA (23%):':<16}{v['iva']:>10.2f} €")
        print(f"{'Total previsto:':<16}{v['total']:>10.2f} €")


# ------------------------------------------------------------
# c) CALCULAR VALOR FINAL (DEVOLUÇÃO)
# ------------------------------------------------------------
def calcular_valor_final(inventario, clientes, alugueres):
    """Conclui um aluguer ativo, atualiza os km do carro e imprime o talão."""
    id_aluguer = pedir_id_aluguer(alugueres)

    if id_aluguer == -1:
        print("Aluguer não encontrado.")
    elif alugueres[id_aluguer]["estado"] != "Ativo":
        print("Esse aluguer já foi concluído.")
    else:
        a = alugueres[id_aluguer]
        carro = inventario[a["matricula"]]

        data_dev = pedir_data("Data de devolução (dd/mm/aaaa): ")
        while diferenca_dias(a["data_inicio"], data_dev) < 0:
            print("A devolução não pode ser anterior ao início do aluguer.")
            data_dev = pedir_data("Data de devolução (dd/mm/aaaa): ")

        km_fim_txt = input("Quilómetros atuais do carro: ").strip()
        while not (km_fim_txt.isdigit() and int(km_fim_txt) >= a["km_inicio"]):
            print(f"Valor inválido (mínimo {a['km_inicio']}).")
            km_fim_txt = input("Quilómetros atuais do carro: ").strip()
        km_fim = int(km_fim_txt)

        dias_previstos = diferenca_dias(a["data_inicio"], a["data_fim"])
        if dias_previstos == 0:
            dias_previstos = 1

        dias_atraso = diferenca_dias(a["data_fim"], data_dev)
        if dias_atraso < 0:
            dias_atraso = 0

        valores = calcular_valores(carro["preco_dia"], dias_previstos, dias_atraso)

        a["data_devolucao"] = data_dev
        a["km_fim"] = km_fim
        a["estado"] = "Concluído"
        a["valor"] = round(valores["total"], 2)
        carro["km"] = km_fim

        cliente = clientes[a["nif"]]
        imprimir_talao(a, cliente, carro, valores, dias_previstos, dias_atraso)


# ------------------------------------------------------------
# EDITAR / ELIMINAR ALUGUER
# ------------------------------------------------------------
def editar_aluguer(inventario, alugueres):
    """Altera a data de fim prevista de um aluguer ativo e recalcula o valor."""
    id_aluguer = pedir_id_aluguer(alugueres)

    if id_aluguer == -1:
        print("Aluguer não encontrado.")
    elif alugueres[id_aluguer]["estado"] != "Ativo":
        print("Só é possível editar alugueres ativos.")
    else:
        a = alugueres[id_aluguer]
        nova_data = pedir_data("Nova data de fim prevista (dd/mm/aaaa): ")
        while diferenca_dias(a["data_inicio"], nova_data) < 0:
            print("A data de fim tem de ser igual ou posterior ao início.")
            nova_data = pedir_data("Nova data de fim prevista (dd/mm/aaaa): ")

        a["data_fim"] = nova_data
        dias = diferenca_dias(a["data_inicio"], nova_data)
        if dias == 0:
            dias = 1
        a["valor"] = round(
            calcular_valores(inventario[a["matricula"]]["preco_dia"], dias, 0)["total"], 2
        )
        print(f"Aluguer atualizado. Novo valor previsto: {a['valor']:.2f} €")


def eliminar_aluguer(alugueres):
    """Cancela (elimina) um aluguer ativo após confirmação do utilizador."""
    id_aluguer = pedir_id_aluguer(alugueres)

    if id_aluguer == -1:
        print("Aluguer não encontrado.")
    elif alugueres[id_aluguer]["estado"] != "Ativo":
        print("Só é possível eliminar alugueres ativos.")
    else:
        confirmar = input(f"Confirmar cancelamento do aluguer {id_aluguer}? (s/n): ").strip().lower()
        if confirmar == "s":
            alugueres.pop(id_aluguer)
            print("Aluguer eliminado.")
        else:
            print("Operação cancelada.")


# ------------------------------------------------------------
# LISTAGEM
# ------------------------------------------------------------
def listar_alugueres(alugueres):
    """Apresenta uma tabela alinhada com todos os alugueres registados."""
    if len(alugueres) == 0:
        print("Não existem alugueres registados.")
    else:
        print()
        print(f"{'ID':>3}  {'Matrícula':<10}{'NIF':<11}{'Início':<12}"
              f"{'Fim prev.':<12}{'Devolução':<12}{'Estado':<11}{'Total €':>10}")
        print("-" * 81)
        for a in alugueres.values():
            devolucao = a["data_devolucao"]
            if devolucao == "":
                devolucao = "-"
            print(f"{a['id']:>3}  {a['matricula']:<10}{a['nif']:<11}"
                  f"{a['data_inicio']:<12}{a['data_fim']:<12}{devolucao:<12}"
                  f"{a['estado']:<11}{a['valor']:>10.2f}")
        print("-" * 81)
        print(f"Total: {len(alugueres)} aluguer(es)")










        # ============================================================
# main.py
# Ficheiro principal que liga todos os módulos do programa.
# ============================================================

# Imports dos módulos do grupo (certifica-te de que os ficheiros .py têm estes nomes exatos)
from carregar_gravar import ler_inventario_csv, processar_inventario, guardar_inventario_csv
from validacoes import (
    validar_nif,
    validar_nome,
    validar_data_nascimento,
    validar_telefone,
    validar_email,
    validar_carta,
)
from datas import data_valida, diferenca_dias, idade_em_anos
from alugueres import (
    inserir_aluguer,
    calcular_valor_previsto,
    calcular_valor_final,
    editar_aluguer,
    eliminar_aluguer,
    listar_alugueres,
)
from estatisticas import estatisticas_preco_frota, top_5_carros_mais_alugados
from graficos import grafico_barras_categoria, painel_resumo


# ------------------------------------------------------------
# MENUS
# ------------------------------------------------------------
def mostra_menu_principal():
    """Apresenta as opções do menu principal."""
    print("\n===== GESTÃO DE ALUGUER DE AUTOMÓVEIS =====")
    print("1 - Carregar / Limpar inventário original")
    print("2 - Gerir carros")
    print("3 - Gerir clientes")
    print("4 - Gerir alugueres")
    print("5 - Estatísticas")
    print("6 - Gráficos")
    print("0 - Guardar e Sair")


def mostra_submenu_carros():
    """Apresenta as opções do submenu de gestão de carros."""
    print("\n--- SUBMENU CARROS ---")
    print("a - Listar todos os carros")
    print("b - Pesquisar carro por matrícula")
    print("0 - Voltar ao menu principal")


def mostra_submenu_clientes():
    """Apresenta as opções do submenu de gestão de clientes."""
    print("\n--- SUBMENU CLIENTES ---")
    print("a - Inserir cliente novo")
    print("b - Listar clientes")
    print("0 - Voltar ao menu principal")


def mostra_submenu_alugueres():
    """Apresenta as opções do submenu de alugueres."""
    print("\n--- SUBMENU ALUGUERES ---")
    print("a - Inserir aluguer novo")
    print("b - Calcular valor previsto")
    print("c - Concluir aluguer (devolução e talão)")
    print("d - Editar data prevista de um aluguer ativo")
    print("e - Eliminar (cancelar) aluguer ativo")
    print("f - Listar alugueres")
    print("0 - Voltar ao menu principal")


def mostra_submenu_graficos():
    """Apresenta as opções do submenu de gráficos."""
    print("\n--- SUBMENU GRÁFICOS ---")
    print("a - Gráfico de barras (Carros por categoria)")
    print("b - Painel-resumo (4 gráficos)")
    print("0 - Voltar ao menu principal")


# ------------------------------------------------------------
# SUBMENU 2: CARROS
# ------------------------------------------------------------
def gerir_submenu_carros(inventario):
    """Controla as operações básicas sobre o dicionário de carros."""
    mostra_submenu_carros()
    opcao = input("Escolha uma opção: ").strip().lower()

    while opcao in ("a", "b"):
        if opcao == "a":
            if len(inventario) == 0:
                print("Inventário vazio. Carregue primeiro os dados (opção 1).")
            else:
                print(f"\n{'Matrícula':<12}{'Marca':<12}{'Modelo':<12}{'Ano':<6}{'Categoria':<12}{'Preço/dia':>10}{'Km':>10}")
                print("-" * 74)
                for mat, d in inventario.items():
                    print(f"{mat:<12}{d['marca']:<12}{d['modelo']:<12}{d['ano']:<6}{d['categoria']:<12}{d['preco_dia']:>9.2f}€{d['km']:>10}")
        elif opcao == "b":
            mat = input("Matrícula a pesquisar: ").strip().upper()
            if mat in inventario:
                d = inventario[mat]
                print(f"\n{mat} -> {d['marca']} {d['modelo']} ({d['ano']}) | {d['categoria']} | {d['combustivel']} | {d['preco_dia']:.2f}€/dia | {d['km']} km")
            else:
                print("Carro não encontrado.")

        mostra_submenu_carros()
        opcao = input("Escolha uma opção: ").strip().lower()

    print("A voltar ao menu principal...")


# ------------------------------------------------------------
# SUBMENU 3: CLIENTES
# ------------------------------------------------------------
def inserir_cliente(clientes):
    """Pede, valida e guarda um novo cliente no dicionário (chave = NIF)."""
    nif = input("NIF (9 algarismos): ").strip()
    while not validar_nif(nif, clientes):
        print("NIF inválido ou já existente.")
        nif = input("NIF (9 algarismos): ").strip()

    nome = input("Nome (pelo menos 2 palavras): ").strip()
    while not validar_nome(nome):
        print("Nome inválido.")
        nome = input("Nome (pelo menos 2 palavras): ").strip()

    data_nasc = input("Data de nascimento (dd/mm/aaaa): ").strip()
    while not validar_data_nascimento(data_nasc):
        print("Data inválida ou cliente com menos de 18 anos.")
        data_nasc = input("Data de nascimento (dd/mm/aaaa): ").strip()

    telefone = input("Telefone (9 algarismos, começa por 2 ou 9): ").strip()
    while not validar_telefone(telefone):
        print("Telefone inválido.")
        telefone = input("Telefone (9 algarismos, começa por 2 ou 9): ").strip()

    email = input("Email: ").strip()
    while not validar_email(email):
        print("Email inválido.")
        email = input("Email: ").strip()

    carta = input("Carta de condução (ex.: L-1234567): ").strip().upper()
    while not validar_carta(carta):
        print("Carta inválida.")
        carta = input("Carta de condução (ex.: L-1234567): ").strip().upper()

    clientes[nif] = {
        "nome": nome,
        "data_nascimento": data_nasc,
        "telefone": telefone,
        "email": email,
        "carta": carta,
    }
    print(f"Cliente {nome} registado com sucesso.")


def gerir_submenu_clientes(clientes):
    """Controla as operações sobre o dicionário de clientes."""
    mostra_submenu_clientes()
    opcao = input("Escolha uma opção: ").strip().lower()

    while opcao in ("a", "b"):
        if opcao == "a":
            inserir_cliente(clientes)
        elif opcao == "b":
            if len(clientes) == 0:
                print("Não existem clientes registados.")
            else:
                print(f"\n{'NIF':<12}{'Nome':<25}{'Nascimento':<13}{'Telefone':<12}{'Carta':<12}")
                print("-" * 74)
                for nif, c in clientes.items():
                    print(f"{nif:<12}{c['nome']:<25}{c['data_nascimento']:<13}{c['telefone']:<12}{c['carta']:<12}")

        mostra_submenu_clientes()
        opcao = input("Escolha uma opção: ").strip().lower()

    print("A voltar ao menu principal...")


# ------------------------------------------------------------
# SUBMENU 4: ALUGUERES
# ------------------------------------------------------------
def gerir_submenu_alugueres(inventario, clientes, alugueres):
    """Controla a navegação e execução das operações de alugueres."""
    mostra_submenu_alugueres()
    opcao = input("Escolha uma opção: ").strip().lower()

    while opcao in ("a", "b", "c", "d", "e", "f"):
        if opcao == "a":
            inserir_aluguer(inventario, clientes, alugueres)
        elif opcao == "b":
            calcular_valor_previsto(inventario, alugueres)
        elif opcao == "c":
            calcular_valor_final(inventario, clientes, alugueres)
        elif opcao == "d":
            editar_aluguer(inventario, alugueres)
        elif opcao == "e":
            eliminar_aluguer(alugueres)
        elif opcao == "f":
            listar_alugueres(alugueres)

        mostra_submenu_alugueres()
        opcao = input("Escolha uma opção: ").strip().lower()

    print("A voltar ao menu principal...")


# ------------------------------------------------------------
# SUBMENU 5: ESTATÍSTICAS
# ------------------------------------------------------------
def mostra_submenu_estatisticas(inventario, alugueres):
    """Calcula e apresenta as estatísticas disponíveis."""
    print("\n--- ESTATÍSTICAS ---")
    media, minimo, maximo, desvio = estatisticas_preco_frota(inventario)
    print(f"Preço/dia -> Média: {media:.2f} € | Mín: {minimo:.2f} € | Máx: {maximo:.2f} € | Desvio Padrão: {desvio:.2f} €")

    print("\nTop 5 carros mais alugados:")
    top5 = top_5_carros_mais_alugados(alugueres)
    if len(top5) == 0:
        print("  (Ainda não existem alugueres registados.)")
    else:
        pos = 1
        for mat, total in top5:
            print(f"  {pos}.º {mat} - {total} aluguer(es)")
            pos = pos + 1


# ------------------------------------------------------------
# SUBMENU 6: GRÁFICOS
# ------------------------------------------------------------
def gerir_submenu_graficos(inventario):
    """Apresenta e gera os gráficos disponíveis."""
    mostra_submenu_graficos()
    opcao = input("Escolha uma opção: ").strip().lower()

    while opcao in ("a", "b"):
        if opcao == "a":
            grafico_barras_categoria(inventario)
        elif opcao == "b":
            painel_resumo(inventario)

        mostra_submenu_graficos()
        opcao = input("Escolha uma opção: ").strip().lower()


# ------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ------------------------------------------------------------
def programa():
    """Função principal que coordena toda a aplicação."""
    inventario = {}
    clientes = {}
    alugueres = {}

    mostra_menu_principal()
    opcao = input("Escolha uma opção: ").strip()

    while opcao != "0":
        if opcao == "1":
            linhas_brutas = ler_inventario_csv("Dados/frota_grupo_A.csv")
            inventario = processar_inventario(linhas_brutas)
        elif opcao == "2":
            gerir_submenu_carros(inventario)
        elif opcao == "3":
            gerir_submenu_clientes(clientes)
        elif opcao == "4":
            gerir_submenu_alugueres(inventario, clientes, alugueres)
        elif opcao == "5":
            mostra_submenu_estatisticas(inventario, alugueres)
        elif opcao == "6":
            gerir_submenu_graficos(inventario)
        else:
            print("Opção inválida. Tente novamente.")

        mostra_menu_principal()
        opcao = input("Escolha uma opção: ").strip()

    if len(inventario) > 0:
        guardar_inventario_csv("Dados/inventario.csv", inventario)
    print("Dados guardados. Programa terminado.")


if __name__ == "__main__":
    programa()