"""Funções de datas com tuplos (dia, mes, ano) e dias desde 01/01/2000."""


def e_bissexto(ano):
    """Indica se um ano é bissexto."""
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)


def dias_no_mes(mes, ano):
    """Devolve o número de dias de um mês num dado ano."""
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


def data_para_tuplo(data_str):
    """Converte dd/mm/aaaa em tuplo (dia, mes, ano) se válida, senão None."""
    partes = data_str.strip().split("/")
    tuplo = None
    if (
        len(partes) == 3
        and partes[0].isdigit()
        and partes[1].isdigit()
        and partes[2].isdigit()
        and len(partes[0]) == 2
        and len(partes[1]) == 2
        and len(partes[2]) == 4
    ):
        dia = int(partes[0])
        mes = int(partes[1])
        ano = int(partes[2])
        max_dias = dias_no_mes(mes, ano)
        if ano >= 1 and 1 <= mes <= 12 and 1 <= dia <= max_dias:
            tuplo = (dia, mes, ano)
    return tuplo


def data_valida(data_str):
    """Valida uma data no formato dd/mm/aaaa."""
    return data_para_tuplo(data_str) is not None


def dias_desde_2000(data_str):
    """Devolve o número de dias desde 01/01/2000 (suporta datas antes e depois)."""
    tuplo = data_para_tuplo(data_str)
    total = None
    if tuplo is not None:
        dia, mes, ano = tuplo
        total = 0
        if ano >= 2000:
            ano_atual = 2000
            while ano_atual < ano:
                total = total + (366 if e_bissexto(ano_atual) else 365)
                ano_atual = ano_atual + 1
        else:
            ano_atual = ano
            while ano_atual < 2000:
                total = total - (366 if e_bissexto(ano_atual) else 365)
                ano_atual = ano_atual + 1

        mes_atual = 1
        while mes_atual < mes:
            total = total + dias_no_mes(mes_atual, ano)
            mes_atual = mes_atual + 1
        total = total + (dia - 1)
    return total


def diferenca_dias(data_inicio, data_fim):
    """Devolve data_fim - data_inicio em dias, ou None se inválida."""
    d_ini = dias_desde_2000(data_inicio)
    d_fim = dias_desde_2000(data_fim)
    diff = None
    if d_ini is not None and d_fim is not None:
        diff = d_fim - d_ini
    return diff


def idade_em_anos(data_nascimento, ref_dia, ref_mes, ref_ano):
    """Calcula a idade na data de referência, ou None se inválida."""
    tuplo = data_para_tuplo(data_nascimento)
    idade = None
    if tuplo is not None:
        dia_n, mes_n, ano_n = tuplo
        idade = ref_ano - ano_n
        if (ref_mes, ref_dia) < (mes_n, dia_n):
            idade = idade - 1
    return idade


def validar_data_nascimento(data_str, ref_dia=26, ref_mes=12, ref_ano=2026):
    """Valida data de nascimento e idade mínima de 18 anos."""
    idade = idade_em_anos(data_str, ref_dia, ref_mes, ref_ano)
    return idade is not None and idade >= 18