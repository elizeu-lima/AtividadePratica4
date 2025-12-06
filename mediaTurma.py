"""
MÉDIA DA TURMA
Calcula a média das notas de uma turma
"""
print("═" * 55)
print("           MÉDIA DA TURMA")
print("═" * 55)

notas = []
contador = 1

print("Digite as notas dos alunos (0 a 10)")
print("Digite -1 para finalizar\n")

while True:
    try:
        nota = float(input(f"Nota do aluno {contador}: "))
        
        if nota == -1:
            break
        
        if nota < 0 or nota > 10:
            print("Nota inválida! Digite um valor entre 0 e 10.")
            continue
        
        notas.append(nota)
        contador += 1
        
    except ValueError:
        print("Digite apenas números!")

if len(notas) > 0:
    media = sum(notas) / len(notas)
    
    print("\n" + "═" * 55)
    print("Resultado:")
    print(f"Total de alunos: {len(notas)}")
    print(f"Notas: {notas}")
    print(f"Média da turma: {media:.2f}")
else:
    print("\nNenhuma nota foi informada.")

print("═" * 55)