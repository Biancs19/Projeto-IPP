"""Validação, normalização e verificações auxiliares de campos."""
import os


def dois_digitos(texto):
    """Verifica se o texto tem exatamente 2 algarismos."""
    limpo = texto.strip()
    return len(limpo) == 2 and limpo.isdigit()


def duas_letras_maiusculas(texto):
    """Verifica se o texto tem exatamente 2 letras maiúsculas."""
    limpo = texto.strip()
    return len(limpo) == 2 and limpo.isalpha() and limpo.isupper()


def validar_matricula(matricula):
    """Valida matrículas portuguesas nos formatos 00-00-AA, 00-AA-00 ou AA-00-AA."""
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


def validar_coerencia_matricula_ano(matricula, ano):
    """Verifica coerência histórica aproximada entre formato da matrícula e ano."""
    limpa = matricula.strip().upper()
    partes = limpa.split("-")
    coerente = False
    if len(partes) == 3:
        p1, p2, p3 = partes[0], partes[1], partes[2]
        if p1.isdigit() and p2.isdigit() and p3.isalpha():
            coerente = ano <= 2006
        elif p1.isdigit() and p2.isalpha() and p3.isdigit():
            coerente = 2005 <= ano <= 2021
        elif p1.isalpha() and p2.isdigit() and p3.isalpha():
            coerente = ano >= 2020
    return coerente


def validar_texto_nao_vazio(texto):
    """Verifica se o texto não fica vazio após remoção de espaços."""
    return len(texto.strip()) > 0


def validar_inteiro_intervalo(texto, minimo, maximo):
    """Verifica se o texto é inteiro dentro de [minimo, maximo]."""
    limpo = texto.strip()
    valido = False
    if limpo.isdigit():
        valor = int(limpo)
        if minimo <= valor <= maximo:
            valido = True
    return valido


def validar_inteiro_minimo(texto, minimo):
    """Verifica se o texto é inteiro maior ou igual a minimo."""
    limpo = texto.strip()
    valido = False
    if limpo.isdigit():
        if int(limpo) >= minimo:
            valido = True
    return valido


def normalizar_categoria(categoria):
    """Normaliza categoria para a grafia oficial ou devolve None."""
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
    return categorias[chave] if chave in categorias else None


def normalizar_combustivel(combustivel):
    """Normaliza combustível para a grafia oficial ou devolve None."""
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
    return combustiveis[chave] if chave in combustiveis else None


def normalizar_preco(texto_preco):
    """Converte preço com vírgula ou ponto para float > 0 arredondado a 2 casas."""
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
                    preco = round(valor, 2)
    return preco


def validar_digito_controlo_nif(nif):
    """Valida o dígito de controlo de um NIF português de 9 algarismos."""
    limpo = nif.strip()
    valido = False
    if len(limpo) == 9 and limpo.isdigit():
        soma = 0
        peso = 9
        i = 0
        while i < 8:
            soma = soma + int(limpo[i]) * peso
            peso = peso - 1
            i = i + 1
        resto = soma % 11
        controlo = 0 if resto < 2 else 11 - resto
        if controlo == int(limpo[8]):
            valido = True
    return valido


def validar_nif(nif, clientes, verificar_controlo=False):
    """Verifica formato, unicidade e opcionalmente dígito de controlo do NIF."""
    limpo = nif.strip()
    base_ok = len(limpo) == 9 and limpo.isdigit() and (limpo not in clientes)
    if verificar_controlo:
        base_ok = base_ok and validar_digito_controlo_nif(limpo)
    return base_ok


def validar_nome(nome):
    """Verifica se o nome tem pelo menos duas palavras válidas."""
    partes = nome.strip().split()
    valido = len(partes) >= 2
    i = 0
    while valido and i < len(partes):
        parte_limpa = partes[i].replace("-", "").replace("'", "")
        if len(parte_limpa) == 0 or not parte_limpa.isalpha():
            valido = False
        i = i + 1
    return valido


def validar_telefone(telefone):
    """Valida telefone com 9 dígitos começados por 2 ou 9."""
    t = telefone.strip()
    return len(t) == 9 and t.isdigit() and (t[0] == "2" or t[0] == "9")


def validar_email(email):
    """Valida email com um único '@' e domínio com ponto."""
    e = email.strip()
    valido = e.count("@") == 1
    if valido:
        _, dominio = e.split("@")
        valido = (
            "." in dominio
            and not dominio.startswith(".")
            and not dominio.endswith(".")
            and " " not in dominio
        )
    return valido


def validar_carta(carta):
    """Valida carta de condução no formato A-0000000."""
    c = carta.strip().upper()
    return len(c) == 9 and c[1] == "-" and c[0].isalpha() and c[2:].isdigit()


def limpar_e_validar_carro(campos):
    """Valida e limpa uma linha do inventário; devolve (matricula, dados, motivo)."""
    resultado = None
    motivo = "numero_campos_invalido"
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

        if not validar_matricula(matricula):
            motivo = "matricula_invalida"
        elif not validar_texto_nao_vazio(marca) or not validar_texto_nao_vazio(modelo):
            motivo = "marca_ou_modelo_vazio"
        elif not validar_inteiro_intervalo(ano_txt, 2000, 2026):
            motivo = "ano_invalido"
        elif categoria is None:
            motivo = "categoria_invalida"
        elif combustivel is None:
            motivo = "combustivel_invalido"
        elif not validar_inteiro_intervalo(lugares_txt, 2, 9):
            motivo = "lugares_invalidos"
        elif preco is None:
            motivo = "preco_invalido"
        elif not validar_inteiro_minimo(km_txt, 0):
            motivo = "km_invalido"
        else:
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
            resultado = (matricula, dados)
            motivo = "ok"
    return (resultado, motivo)















"""Leitura, pré-processamento e gravação de ficheiros CSV."""

import csv

CABECALHO_INVENTARIO = [
    "matricula", "marca", "modelo", "ano", "categoria",
    "combustivel", "lugares", "preco_dia", "km",
]
CABECALHO_CLIENTES = ["nif", "nome", "data_nascimento", "telefone", "email", "carta"]
CABECALHO_ALUGUERES = [
    "id", "matricula", "nif", "data_inicio", "data_fim",
    "data_devolucao", "km_inicio", "km_fim", "valor", "estado",
]


def linha_vazia(campos):
    """Indica se todos os campos da linha estão vazios."""
    vazia = True
    for campo in campos:
        if campo.strip() != "":
            vazia = False
    return vazia


def ler_inventario_csv(nome_ficheiro):
    """Lê o CSV fornecido (sem cabeçalho) para uma lista de listas."""
    linhas = []
    with open(nome_ficheiro, "r", encoding="utf-8", newline="") as ficheiro:
        leitor = csv.reader(ficheiro, delimiter=";")
        primeira_linha = True
        for linha in leitor:
            if primeira_linha:
                primeira_linha = False
            else:
                linhas.append(linha)
    return linhas


def guardar_inventario_csv(nome_ficheiro, inventario):
    """Grava o dicionário de inventário em CSV separado por ';'."""
    with open(nome_ficheiro, "w", encoding="utf-8", newline="") as ficheiro:
        escritor = csv.writer(ficheiro, delimiter=";")
        escritor.writerow(CABECALHO_INVENTARIO)
        for matricula, dados in inventario.items():
            escritor.writerow([
                matricula,
                dados["marca"],
                dados["modelo"],
                str(dados["ano"]),
                dados["categoria"],
                dados["combustivel"],
                str(dados["lugares"]),
                f"{dados['preco_dia']:.2f}",
                str(dados["km"]),
            ])


def processar_inventario(linhas_csv, ficheiro_destino="inventario.csv"):
    """Limpa duplicados/inválidos, grava inventario.csv e devolve o dicionário."""
    inventario = {}

    for linha in linhas_csv:
        if linha_vazia(linha):
            continue

        resultado = limpar_e_validar_carro(linha)
        if not resultado:
            continue

        if isinstance(resultado, tuple) and len(resultado) == 2:
            payload, estado = resultado
            if not isinstance(estado, str) or estado.strip().lower() != "ok":
                continue
        else:
            payload = resultado

        if isinstance(payload, tuple) and len(payload) == 2:
            matricula, dados_raw = payload
        elif isinstance(payload, dict):
            dados_raw = payload
            matricula = dados_raw.get("matricula", dados_raw.get("MATRICULA", ""))
        else:
            continue

        if not isinstance(dados_raw, dict):
            continue

        dados = {str(k).strip().lower(): v for k, v in dados_raw.items()}
        matricula = str(matricula or dados.get("matricula", "")).strip().upper()

        if not matricula or matricula in inventario:
            continue

        dados["matricula"] = matricula
        inventario[matricula] = dados

    guardar_inventario_csv(ficheiro_destino, inventario)
    return inventario

def guardar_inventario_csv(nome_ficheiro, inventario):
    with open(nome_ficheiro, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["matricula", "marca", "modelo", "ano", "categoria", "combustivel", "preco_dia", "km"])
        for matricula, dados in inventario.items():
            if not isinstance(dados, dict):
                continue
            writer.writerow([
                matricula,
                dados.get("marca", ""),
                dados.get("modelo", ""),
                dados.get("ano", ""),
                dados.get("categoria", ""),
                dados.get("combustivel", ""),
                dados.get("preco_dia", ""),
                dados.get("km", ""),
            ])



def carregar_clientes_csv(nome_ficheiro):
    """Carrega clientes.csv para um dicionário indexado por NIF."""
    clientes = {}
    with open(nome_ficheiro, "r", encoding="utf-8", newline="") as ficheiro:
        leitor = csv.reader(ficheiro, delimiter=";")
        primeira = True
        for linha in leitor:
            if primeira:
                primeira = False
            elif len(linha) == 6:
                nif = linha[0].strip()
                clientes[nif] = {
                    "nome": linha[1].strip(),
                    "data_nascimento": linha[2].strip(),
                    "telefone": linha[3].strip(),
                    "email": linha[4].strip(),
                    "carta": linha[5].strip().upper(),
                }
    return clientes


def guardar_clientes_csv(nome_ficheiro, clientes):
    """Grava clientes.csv."""
    with open(nome_ficheiro, "w", encoding="utf-8", newline="") as ficheiro:
        escritor = csv.writer(ficheiro, delimiter=";")
        escritor.writerow(CABECALHO_CLIENTES)
        for nif, c in clientes.items():
            escritor.writerow([
                nif, c["nome"], c["data_nascimento"],
                c["telefone"], c["email"], c["carta"],
            ])


def carregar_alugueres_csv(nome_ficheiro):
    """Carrega alugueres.csv para um dicionário indexado por ID inteiro."""
    alugueres = {}
    with open(nome_ficheiro, "r", encoding="utf-8", newline="") as ficheiro:
        leitor = csv.reader(ficheiro, delimiter=";")
        primeira = True
        for linha in leitor:
            if primeira:
                primeira = False
            elif len(linha) == 10 and linha[0].strip().isdigit():
                id_alu = int(linha[0].strip())
                km_fim = int(linha[7].strip()) if linha[7].strip().isdigit() else ""
                valor_txt = linha[8].strip().replace(",", ".")
                valor = float(valor_txt) if valor_txt != "" else 0.0
                alugueres[id_alu] = {
                    "id": id_alu,
                    "matricula": linha[1].strip().upper(),
                    "nif": linha[2].strip(),
                    "data_inicio": linha[3].strip(),
                    "data_fim": linha[4].strip(),
                    "data_devolucao": linha[5].strip(),
                    "km_inicio": int(linha[6].strip()),
                    "km_fim": km_fim,
                    "valor": valor,
                    "estado": linha[9].strip(),
                }
    return alugueres


def guardar_alugueres_csv(nome_ficheiro, alugueres):
    """Grava alugueres.csv."""
    with open(nome_ficheiro, "w", encoding="utf-8", newline="") as ficheiro:
        escritor = csv.writer(ficheiro, delimiter=";")
        escritor.writerow(CABECALHO_ALUGUERES)
        for id_alu, a in alugueres.items():
            escritor.writerow([
                id_alu, a["matricula"], a["nif"], a["data_inicio"],
                a["data_fim"], a["data_devolucao"], a["km_inicio"],
                a["km_fim"], f"{a['valor']:.2f}", a["estado"],
            ])