# ============================================================
# main.py
# Ficheiro principal que liga todos os módulos do programa.
# ============================================================

# Imports dos módulos do grupo (certifica-te de que os ficheiros .py têm estes nomes exatos)
from carregar_gravar import ler_inventario_csv, processar_inventario, guardar_inventario_csv
from Temas.validacoes import (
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
from Temas.estatisticas import estatisticas_preco_frota, top_5_carros_mais_alugados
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