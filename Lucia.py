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