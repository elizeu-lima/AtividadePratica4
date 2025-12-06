"""
VALIDADOR DE SENHA
Valida se a senha atende aos critérios de segurança
"""
def validar_senha(senha):
    erros = []
    
    # Critério 1: Pelo menos 8 caracteres
    if len(senha) < 8:
        erros.append(f"- Deve ter pelo menos 8 caracteres (atual: {len(senha)})")
    
    # Critério 2: Pelo menos um número
    tem_numero = any(caractere.isdigit() for caractere in senha)
    if not tem_numero:
        erros.append("- Deve conter pelo menos um número")
    
    return erros

print("═" * 55)
print("           VALIDADOR DE SENHA")
print("═" * 55)

print("Critérios da senha:")
print("1. Pelo menos 8 caracteres")
print("2. Pelo menos um número")
print()

while True:
    senha = input("Digite sua senha: ")
    
    if not senha:
        print("Senha não pode ser vazia!")
        continue
    
    erros = validar_senha(senha)
    
    if erros:
        print("Senha inválida! Motivos:")
        for erro in erros:
            print(erro)
        print()
        
        continuar = input("Deseja tentar novamente? (s/n): ").lower()
        if continuar != 's':
            break
    else:
        print("✅ Senha válida! Atende a todos os critérios.")
        break

print("═" * 55)