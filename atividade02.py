# Senha correta para acesso
SENHA_CORRETA = "705080"

# Solicita que o usuário digite a senha
senha_digitada = input("Digite a senha para acessar o setor: ")

# Verifica se a senha está correta
if senha_digitada == SENHA_CORRETA:
    print("Entrada liberada! Acesso autorizado.")
else:
    print("Entrada não autorizada! Senha incorreta.")