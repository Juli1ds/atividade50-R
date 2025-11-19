# Leia o nome do aluno e três notas (0–10). Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.
nome = str(input("Digite seu nome: "))
nota1 = float(input("Digite sua nota construida: "))
nota2 = float(input("Digite sua nota parcial: "))
nota3 = float(input("Digite sua nota global: "))
média = (nota1+nota2+nota3)/3
print(f"sua média é {média}")
if média>= 7.0:
    print("Aprovado")
elif (média<5.0) and (média>6.9):
    print("Recuperação")
else:
    print("Reprovado")