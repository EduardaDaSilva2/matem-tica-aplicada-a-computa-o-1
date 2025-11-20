# Definindo a exigência mínima de renda e o percentual máximo de comprometimento
RENDA_MINIMA = 8500.00
PERCENTUAL_MAXIMO_COMPROMETIMENTO = 0.20  # 20%

def verificar_financiamento():
    """
    Solicita os dados do cliente e verifica se o financiamento imobiliário será liberado.
    """
    print("--- Verificação de Financiamento Imobiliário ---")

    # 1. Solicita a renda mensal líquida
    try:
        renda_liquida = float(input("Digite a sua renda mensal líquida (R$): "))
    except ValueError:
        print("\n Erro: Renda inválida. Por favor, digite um valor numérico.")
        return

    # 2. Solicita o total de outros financiamentos/empréstimos
    try:
        comprometimento_outros = float(input("Digite o total mensal de outros financiamentos/empréstimos (R$): "))
    except ValueError:
        print("\n Erro: Valor de comprometimento inválido. Por favor, digite um valor numérico.")
        return

    print("\n--- Resultado da Análise ---")

    # 3. Verifica a primeira condição: Renda mínima
    if renda_liquida >= RENDA_MINIMA:
        condicao_renda = True
        print(f" Condição 1 (Renda Mínima): Sua renda de R$ {renda_liquida:.2f} é maior ou igual a R$ {RENDA_MINIMA:.2f}.")
    else:
        condicao_renda = False
        print(f" Condição 1 (Renda Mínima): Sua renda de R$ {renda_liquida:.2f} é inferior a R$ {RENDA_MINIMA:.2f}.")

    # 4. Verifica a segunda condição: Limite de comprometimento
    limite_comprometimento = renda_liquida * PERCENTUAL_MAXIMO_COMPROMETIMENTO

    if comprometimento_outros <= limite_comprometimento:
        condicao_comprometimento = True
        print(f" Condição 2 (Comprometimento): Seu total de R$ {comprometimento_outros:.2f} não ultrapassa o limite de 20% (R$ {limite_comprometimento:.2f}).")
    else:
        condicao_comprometimento = False
        print(f" Condição 2 (Comprometimento): Seu total de R$ {comprometimento_outros:.2f} ultrapassa o limite de 20% (R$ {limite_comprometimento:.2f}).")

    # 5. Resultado final
    print("-" * 30)

    if condicao_renda and condicao_comprometimento:
        print(" FINANCIAMENTO LIBERADO! As duas condições foram atendidas.")
    else:
        print(" FINANCIAMENTO NEGADO. Pelo menos uma das condições não foi atendida.")

# Executa a função principal
if __name__ == "__main__":
    verificar_financiamento()