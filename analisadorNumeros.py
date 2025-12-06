"""
ANALISADOR DE NÚMEROS
Analisa números e classifica como pares ou ímpares
"""
print("═" * 55)
print("           ANALISADOR DE NÚMEROS")
print("═" * 55)

numeros = []
pares = []
impares = []

print("Digite números para análise")
print("Digite -1 para finalizar\n")

contador = 1
while True:
    try:
        numero = input(f"Digite um número: ")
        
        # Verifica se é -1 para sair
        if numero == "-1":
            break
        
        numero_int = int(numero)
        numeros.append(numero_int)
        
        # Classifica como par ou ímpar
        if numero_int % 2 == 0:
            pares.append(numero_int)
        else:
            impares.append(numero_int)
        
        contador += 1
        
    except ValueError:
        print("Digite apenas números inteiros válidos!")

if numeros:
    print("\n" + "═" * 55)
    print("Resultado:")
    print(f"Números inseridos: {numeros}")
    
    if pares:
        pares_str = ", ".join(str(n) for n in pares)
        print(f"Pares: {pares_str} (total: {len(pares)})")
    else:
        print("Pares: Nenhum")
    
    if impares:
        impares_str = ", ".join(str(n) for n in impares)
        print(f"Ímpares: {impares_str} (total: {len(impares)})")
    else:
        print("Ímpares: Nenhum")
        
    print(f"\nTotal de números analisados: {len(numeros)}")
else:
    print("\nNenhum número foi informado.")

print("═" * 55)