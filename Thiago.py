def ano_bissesto(ano):
    if ano % 400 == 0:
        return True
    elif ano % 100 == 0:
        return False
    elif ano % 4 == 0:
        return True
    else:
        return False
from validacoes import ano_bissexto
print(ano_bissexto(2024))
print(ano_bissexto(2025))
print(ano_bissexto(1900))
print(ano_bissexto(2000))