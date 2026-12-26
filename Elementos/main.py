import os
import sys
import math

PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
if PASTA_ATUAL not in sys.path:
    sys.path.insert(0, PASTA_ATUAL)

import Graciana
import Thiago
import Lucia
import Biancs


def estatisticas_preco_frota(inventario):
    n = len(inventario)
    if n == 0:
        return (0.0, 0.0, 0.0, 0.0)

    total = 0.0
    primeiro = True
    minimo = 0.0
    maximo = 0.0
    for dados in inventario.values():
        preco = dados["preco_dia"]
        total = total + preco
        if primeiro:
            minimo = preco
            maximo = preco
            primeiro = False
        else:
            if preco < minimo:
                minimo = preco
            if preco > maximo:
                maximo = preco

    media = total / n
    soma_quad = 0.0
    for dados in inventario.values():
        diff = dados["preco_dia"] - media
        soma_quad = soma_quad + (diff * diff)
    desvio = math.sqrt(soma_quad / n)
    return (media, minimo, maximo, desvio)


def top_5_carros_mais_alugados(alugueres):
    contagens = {}
    for aluguer in alugueres.values():
        mat = aluguer["matricula"]
        contagens[mat] = contagens.get(mat, 0) + 1

    pares = []
    for mat, total in contagens.items():
        pares.append([mat, total])

    i = 0
    while i < len(pares):
        j = i + 1
        while j < len(pares):
            if pares[j][1] > pares[i][1]:
                temp = pares[i]
                pares[i] = pares[j]
                pares[j] = temp
            j = j + 1
        i = i + 1

    top5 = []
    k = 0
    while k < len(pares) and k < 5:
        top5.append((pares[k][0], pares[k][1]))
        k = k + 1
    return top5


def mostrar_menu_principal():
    print("\n===== GESTÃO DE ALUGUER DE AUTOMÓVEIS =====")
    print("1 - Carregar / Limpar inventário original")
    print("2 - Gerir carros")
    print("3 - Gerir clientes")
    print("4 - Gerir alugueres")
    print("5 - Estatísticas")
    print("6 - Gráficos")
    print("0 - Guardar e Sair")


def menu_carros(inventario):
    opcao = "a"
    while opcao in ("a", "b"):
        print("\n--- SUBMENU CARROS ---")
        print("a - Listar todos os carros")
        print("b - Pesquisar carro por matrícula")
        print("0 - Voltar")
        opcao = input("Opção: ").strip().lower()

        if inventario is None:
            inventario = {}

        if opcao == "a":
            if len(inventario) == 0:
                print("Inventário vazio.")
            else:
                print(f"\n{'Matrícula':<12}{'Marca':<12}{'Modelo':<12}{'Ano':<6}{'Cat.':<12}{'€/dia':>8}{'Km':>10}")
                print("-" * 72)
                for mat, d in inventario.items():
                    print(f"{mat:<12}{d['marca']:<12}{d['modelo']:<12}{d['ano']:<6}{d['categoria']:<12}{d['preco_dia']:>7.2f}€{d['km']:>10}")
        elif opcao == "b":
            mat = input("Matrícula: ").strip().upper()
            if mat in inventario:
                d = inventario[mat]
                print(f"{mat} -> {d['marca']} {d['modelo']} ({d['ano']}) | {d['categoria']} | {d['combustivel']} | {d['preco_dia']:.2f}€/dia | {d['km']} km")
            else:
                print("Carro não encontrado.")


def inserir_cliente(clientes):
    nif = input("NIF (9 dígitos): ").strip()
    while not Graciana.validar_nif(nif, clientes):
        print("NIF inválido ou já existente.")
        nif = input("NIF (9 dígitos): ").strip()

    nome = input("Nome (mín. 2 palavras): ").strip()
    while not Graciana.validar_nome(nome):
        print("Nome inválido.")
        nome = input("Nome (mín. 2 palavras): ").strip()

    data_nasc = input("Data de nascimento (dd/mm/aaaa): ").strip()
    while not Thiago.validar_data_nascimento(data_nasc):
        print("Data inválida ou menor de 18 anos.")
        data_nasc = input("Data de nascimento (dd/mm/aaaa): ").strip()

    telefone = input("Telefone (9 dígitos): ").strip()
    while not Graciana.validar_telefone(telefone):
        print("Telefone inválido.")
        telefone = input("Telefone (9 dígitos): ").strip()

    email = input("Email: ").strip()
    while not Graciana.validar_email(email):
        print("Email inválido.")
        email = input("Email: ").strip()

    carta = input("Carta de condução (ex.: L-1234567): ").strip().upper()
    while not Graciana.validar_carta(carta):
        print("Carta inválida.")
        carta = input("Carta de condução (ex.: L-1234567): ").strip().upper()

    clientes[nif] = {
        "nome": nome,
        "data_nascimento": data_nasc,
        "telefone": telefone,
        "email": email,
        "carta": carta,
    }
    print("Cliente registado.")


def menu_clientes(clientes):
    opcao = "a"
    while opcao in ("a", "b"):
        print("\n--- SUBMENU CLIENTES ---")
        print("a - Inserir cliente")
        print("b - Listar clientes")
        print("0 - Voltar")
        opcao = input("Opção: ").strip().lower()

        if opcao == "a":
            inserir_cliente(clientes)
        elif opcao == "b":
            if len(clientes) == 0:
                print("Sem clientes registados.")
            else:
                print(f"\n{'NIF':<12}{'Nome':<24}{'Nasc.':<12}{'Tel.':<11}{'Carta':<11}")
                print("-" * 70)
                for nif, c in clientes.items():
                    print(f"{nif:<12}{c['nome']:<24}{c['data_nascimento']:<12}{c['telefone']:<11}{c['carta']:<11}")


def menu_alugueres(inventario, clientes, alugueres):
    opcao = "a"
    while opcao in ("a", "b", "c", "d", "e", "f"):
        print("\n--- SUBMENU ALUGUERES ---")
        print("a - Inserir aluguer")
        print("b - Calcular valor previsto")
        print("c - Concluir aluguer")
        print("d - Editar data prevista")
        print("e - Eliminar aluguer ativo")
        print("f - Listar alugueres")
        print("0 - Voltar")
        opcao = input("Opção: ").strip().lower()

        if opcao == "a":
            Lucia.inserir_aluguer(inventario, clientes, alugueres)
        elif opcao == "b":
            Lucia.calcular_valor_previsto(inventario, alugueres)
        elif opcao == "c":
            Lucia.calcular_valor_final(inventario, clientes, alugueres)
        elif opcao == "d":
            Lucia.editar_aluguer(inventario, alugueres)
        elif opcao == "e":
            Lucia.eliminar_aluguer(alugueres)
        elif opcao == "f":
            Lucia.listar_alugueres(alugueres)


def menu_estatisticas(inventario, alugueres):
    media, minimo, maximo, desvio = estatisticas_preco_frota(inventario)
    print(f"\nPreço/dia -> Média: {media:.2f} € | Mín: {minimo:.2f} € | Máx: {maximo:.2f} € | DP: {desvio:.2f} €")
    top5 = top_5_carros_mais_alugados(alugueres)
    print("Top 5 carros mais alugados:")
    if len(top5) == 0:
        print("  (Sem alugueres)")
    else:
        pos = 1
        for mat, total in top5:
            print(f"  {pos}.º {mat} - {total} aluguer(es)")
            pos = pos + 1


def menu_graficos(inventario, alugueres):
    opcao = "a"
    while opcao in ("a", "b"):
        print("\n--- SUBMENU GRÁFICOS ---")
        print("a - Gráfico de barras (Carros por categoria)")
        print("b - Painel resumo")
        print("0 - Voltar")
        opcao = input("Opção: ").strip().lower()

        if opcao == "a":
            Biancs.grafico_barras_categoria(inventario)
        elif opcao == "b":
            Biancs.painel_resumo(inventario, alugueres)


def programa():
    inventario = {}
    clientes = {}
    alugueres = {}

    caminho_frota = os.path.join(PASTA_ATUAL, "..", "dados", "frota_grupo_A.csv")
    caminho_inventario = os.path.join(PASTA_ATUAL, "..", "dados", "inventario.csv")
    caminho_clientes = os.path.join(PASTA_ATUAL, "..", "dados", "clientes.csv")
    caminho_alugueres = os.path.join(PASTA_ATUAL, "..", "dados", "alugueres.csv")

    opcao = ""
    while opcao != "0":
        mostrar_menu_principal()
        opcao = input("Opção: ").strip()

        if opcao == "1":
            linhas = Graciana.ler_inventario_csv(caminho_frota)
            resultado = Graciana.processar_inventario(linhas, caminho_inventario)
            if isinstance(resultado, dict):
                inventario = resultado
            else:
                print("Aviso: processar_inventario devolveu None.")
        elif opcao == "2":
            menu_carros(inventario)
        elif opcao == "3":
            menu_clientes(clientes)
        elif opcao == "4":
            menu_alugueres(inventario, clientes, alugueres)
        elif opcao == "5":
            menu_estatisticas(inventario, alugueres)
        elif opcao == "6":
            menu_graficos(inventario, alugueres)
        elif opcao != "0":
            print("Opção inválida.")

    Graciana.guardar_inventario_csv(caminho_inventario, inventario)
    Graciana.guardar_clientes_csv(caminho_clientes, clientes)
    Graciana.guardar_alugueres_csv(caminho_alugueres, alugueres)
    print("Dados guardados. Programa terminado.")

if __name__ == "__main__":
    programa()