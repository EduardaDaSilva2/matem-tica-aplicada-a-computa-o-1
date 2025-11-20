# Definindo os pesos das atividades
PESO_AP1 = 0.20  # 20%
PESO_AP2 = 0.30  # 30%
PESO_PO = 0.50   # 50%

# --- Coleta de Dados ---
print("CÁLCULO DA NOTA DA DISCIPLINA")

try:
    # Solicita as notas e converte para float
    ap1 = float(input("Informe a nota da 1ª Atividade Prática (AP1): "))
    ap2 = float(input("Informe a nota da 2ª Atividade Prática (AP2): "))
    po = float(input("Informe a nota da Prova Objetiva (PO): "))

except ValueError:
    print("\n Erro: Por favor, insira apenas valores numéricos para as notas.")
    # Encerra o programa se a entrada for inválida
    exit()

# --- Cálculo da Nota Final (Média Ponderada) ---
# Nota Final = (Nota AP1 * Peso AP1) + (Nota AP2 * Peso AP2) + (Nota PO * Peso PO)
nota_disciplina = (ap1 * PESO_AP1) + (ap2 * PESO_AP2) + (po * PESO_PO)

# Formata a nota da disciplina com uma casa decimal
nota_disciplina_formatada = round(nota_disciplina, 1)

# --- Determinação da Situação ---
situacao = ""
if nota_disciplina_formatada < 30.0:
    situacao = "REPROVADO"
elif 30.0 <= nota_disciplina_formatada < 70.0:
    situacao = "EM EXAME FINAL"
else:  # nota_disciplina_formatada >= 70.0
    situacao = "APROVADO"

# --- Exibição dos Resultados ---
print("\n RESULTADO DA DISCIPLINA ")
print(f"Nota Obtida na Disciplina: {nota_disciplina_formatada}")
print(f"Situação: {situacao}")