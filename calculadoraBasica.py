"""
CALCULADORA BÁSICA
Calculadora com operações básicas
"""
def mostrar_menu():
    print("═" * 55)
    print("           CALCULADORA BÁSICA")
    print("═" * 55)
    print("\nOperações disponíveis:")
    print("1 - Adição (+)")
    print("2 - Subtração (-)")
    print("3 - Multiplicação (*)")
    print("4 - Divisão (/)")
    print("5 - Sair")

def calcular(opcao, num1, num2):
    if opcao == 1:
        resultado = num1 + num2
        operacao = "+"
    elif opcao == 2:
        resultado = num1 - num2
        operacao = "-"
    elif opcao == 3:
        resultado = num1 * num2
        operacao = "*"
    elif opcao == 4:
        if num2 == 0:
            return None, "Erro: Divisão por zero!"
        resultado = num1 / num2
        operacao = "/"
    
    return resultado, operacao

# Programa principal
while True:
    mostrar_menu()
    
    try:
        opcao = int(input("\nEscolha uma operação (1-5): "))
        
        if opcao == 5:
            print("\nEncerrando calculadora. Até logo!")
            break
        
        if opcao < 1 or opcao > 5:
            print("Opção inválida! Escolha entre 1 e 5.")
            continue
        
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        
        resultado, operacao = calcular(opcao, num1, num2)
        
        if resultado is None:
            print(f"\n{operacao}")
        else:
            print(f"\nResultado: {num1} {operacao} {num2} = {resultado}")
        
        input("\nPressione Enter para continuar...")
        
    except ValueError:
        print("Entrada inválida! Digite apenas números.")
    except Exception as e:
        print(f"Erro inesperado: {e}")

print("═" * 55)