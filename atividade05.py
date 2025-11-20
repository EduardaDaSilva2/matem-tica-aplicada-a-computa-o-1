def verificar_acesso():
    # Senhas autorizadas
    SENHA_1 = "705080"
    SENHA_2 = "999999"

    # Solicita a senha ao usuário
    senha_digitada = input(" Por favor, digite a senha de acesso: ")

    # Verifica se a senha digitada corresponde a alguma das senhas autorizadas
    if senha_digitada == SENHA_1 or senha_digitada == SENHA_2:
        # Senha correta
        print("\n Entrada liberada! Bem-vindo(a) ao setor.")
    else:
        # Senha incorreta
        print("\n Entrada não autorizada! A senha digitada está incorreta.")

# Chama a função para iniciar o programa
verificar_acesso()