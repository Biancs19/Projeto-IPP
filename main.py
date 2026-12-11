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
def mostra_menu():
    print("Menu principal do programa")
    print("\n===== GESTÃO DE ALUGUER DE AUTOMÓVEIS =====")
    print("1 - Gerir carros")
    print("2 - Gerir clientes")
    print("3 - Registar aluguer")
    print("4 - Registar devolução")
    print("0 - Sair")


def main():
    mostra_menu()

    opcao = input("Escolha uma opção: ")
    while opcao in ('1','2','3','4'): 
    
        if opcao == "1":
            print("Escolheu a opção de gerir carros.")

        elif opcao == "2":
            print("Escolheu a opção de gerir clientes.")

        elif opcao == "3":
            print("Escolheu a opção de registar um aluguer.")

        elif opcao == "4":
            print("Escolheu a opção de registar uma devolução.")

        elif opcao == "0":
            print("Programa terminado.")

        else:
            print("Opção inválida.")
        mostra_menu()
        opcao = input("Escolha uma opção: ")


if __name__ == "__main__":
    main()

def gerir_opcao1():
    opcao = input('Escolha uma opção: ')
    while opcao in ('1','2','3','4','5','6','7','8','9'):
        if opcao == "1":
            print("Escolheu a opção de listar matricula.")

        elif opcao == "2":
            print("Escolheu a opção de adicionar um carro.")

        elif opcao == "3":
            print("Escolheu a opção de remover um carro.")

        elif opcao == "4":
            print("Escolheu a opção de atualizar informações de um carro.")

        elif opcao == "5":
            print("Escolheu a opção de pesquisar um carro.")

        elif opcao == "6":
            print("Escolheu a opção de listar carros disponíveis para aluguer.")

        elif opcao == "7":
            print("Escolheu a opção de listar carros alugados.")

        elif opcao == "8":
            print("Escolheu a opção de listar carros por categoria.")

        elif opcao == "9":
            print("Escolheu a opção de listar carros por marca.")

        else:
            print("Opção inválida.")
        