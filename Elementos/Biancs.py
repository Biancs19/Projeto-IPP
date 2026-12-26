"""Gráficos com matplotlib.pyplot para apoio à gestão da frota."""

import matplotlib.pyplot as plt


def grafico_barras_categoria(inventario, guardar=False):
    """Gráfico de barras com n.º de carros por categoria."""
    contagens = {}
    for c in inventario.values():
        cat = c["categoria"]
        contagens[cat] = contagens.get(cat, 0) + 1
    plt.figure(figsize=(8, 5))
    plt.bar(list(contagens.keys()), list(contagens.values()))
    plt.title("Carros por Categoria")
    plt.xlabel("Categoria")
    plt.ylabel("N.º de carros")
    plt.tight_layout()
    if guardar:
        plt.savefig("grafico_categorias.png")
    plt.show()


def grafico_circular_combustivel(inventario, guardar=False):
    """Gráfico circular da distribuição da frota por combustível."""
    contagens = {}
    for c in inventario.values():
        comb = c["combustivel"]
        contagens[comb] = contagens.get(comb, 0) + 1
    plt.figure(figsize=(7, 7))
    plt.pie(list(contagens.values()), labels=list(contagens.keys()), autopct="%1.1f%%")
    plt.title("Distribuição da Frota por Combustível")
    plt.tight_layout()
    if guardar:
        plt.savefig("grafico_combustivel.png")
    plt.show()


def histograma_km(inventario, guardar=False):
    """Histograma dos quilómetros dos carros."""
    kms = [c["km"] for c in inventario.values()]
    plt.figure(figsize=(8, 5))
    plt.hist(kms, bins=8)
    plt.title("Histograma de Quilómetros")
    plt.xlabel("Quilómetros")
    plt.ylabel("Frequência")
    plt.tight_layout()
    if guardar:
        plt.savefig("histograma_km.png")
    plt.show()


def grafico_linhas_receita_mensal(alugueres, guardar=False):
    """Gráfico de linhas com receita mensal."""
    receita = {}
    for a in alugueres.values():
        partes = a["data_inicio"].split("/")
        chave = f"{partes[2]}-{partes[1]}" if len(partes) == 3 else "N/D"
        receita[chave] = receita.get(chave, 0.0) + a["valor"]
    chaves = sorted(list(receita.keys()))
    valores = [receita[k] for k in chaves]
    plt.figure(figsize=(8, 5))
    plt.plot(chaves, valores, marker="o", label="Receita (€)")
    plt.title("Receita Mensal")
    plt.xlabel("Mês")
    plt.ylabel("Receita (€)")
    plt.legend()
    plt.tight_layout()
    if guardar:
        plt.savefig("receita_mensal.png")
    plt.show()


def dispersao_ano_km(inventario, guardar=False):
    """Gráfico de dispersão do ano em função dos km."""
    anos = [c["ano"] for c in inventario.values()]
    kms = [c["km"] for c in inventario.values()]
    plt.figure(figsize=(8, 5))
    plt.scatter(anos, kms)
    plt.title("Ano vs Quilómetros")
    plt.xlabel("Ano")
    plt.ylabel("Quilómetros")
    plt.tight_layout()
    if guardar:
        plt.savefig("dispersao_ano_km.png")
    plt.show()


def painel_resumo(inventario, alugueres, guardar=False):
    """Painel com 4 gráficos (subplot) para apoio à gestão."""
    fig, eixos = plt.subplots(2, 2, figsize=(11, 8))

    cats = {}
    for c in inventario.values():
        cats[c["categoria"]] = cats.get(c["categoria"], 0) + 1
    eixos[0, 0].bar(list(cats.keys()), list(cats.values()))
    eixos[0, 0].set_title("Carros por Categoria")

    combs = {}
    for c in inventario.values():
        combs[c["combustivel"]] = combs.get(c["combustivel"], 0) + 1
    eixos[0, 1].pie(list(combs.values()), labels=list(combs.keys()), autopct="%1.0f%%")
    eixos[0, 1].set_title("Por Combustível")

    kms = [c["km"] for c in inventario.values()]
    eixos[1, 0].hist(kms, bins=6)
    eixos[1, 0].set_title("Distribuição de KM")

    receita = {}
    for a in alugueres.values():
        partes = a["data_inicio"].split("/")
        chave = f"{partes[2]}-{partes[1]}" if len(partes) == 3 else "N/D"
        receita[chave] = receita.get(chave, 0.0) + a["valor"]
    chaves = sorted(list(receita.keys()))
    eixos[1, 1].plot(chaves, [receita[k] for k in chaves], marker="o")
    eixos[1, 1].set_title("Receita Mensal")

    fig.suptitle("Painel Resumo - Gestão de Frota")
    plt.tight_layout()
    if guardar:
        plt.savefig("painel_resumo.png")
    plt.show()