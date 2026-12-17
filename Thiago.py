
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


def diferenca_dias(data_inicio, data_fim):
    diferenca = None

    if data_valida(data_inicio) and data_valida(data_fim):
        dias_inicio = dias_desde_inicio_ano(data_inicio)
        dias_fim = dias_desde_inicio_ano(data_fim)

        diferenca = dias_fim - dias_inicio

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
