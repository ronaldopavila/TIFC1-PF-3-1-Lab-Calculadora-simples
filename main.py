# Um sinal de igual (=) guarda um valor na memória.
# Criamos a caixinha 'continuar' com a letra 's'.
continuar = "s"

# 'while' significa 'enquanto'.
# Dois sinais de igual (==) servem para comparar.
# Aqui perguntamos: 'continuar' é igual a 's' ou 'S'?
# Enquanto for verdade, repete o bloco abaixo.
while continuar == "s" or continuar == "S":
    
    # 'print' mostra frases na tela.
    # Os três sinais (===) dentro das aspas são só
    # enfeite visual para o título da calculadora.
    print("=== CALCULADORA ===")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    # 'input' pausa e espera você digitar no teclado.
    # O sinal (=) guarda o que foi digitado em 'opcao'.
    opcao = input("Escolha uma operação: ")

    # Pedimos os dois números para a conta.
    # 'float' avisa que é número (inteiro ou decimal).
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    # 'if' (se) e 'elif' (senão, se) tomam decisões.
    # Usamos (==) para comparar o valor de 'opcao'.
    
    # Se 'opcao' for igual a '1', soma os números:
    if opcao == "1":
        resultado = num1 + num2
        print("Resultado:", resultado)

    # Senão, se 'opcao' for igual a '2', diminui:
    elif opcao == "2":
        resultado = num1 - num2
        print("Resultado:", resultado)

    # Senão, se 'opcao' for igual a '3', multiplica (*):
    elif opcao == "3":
        resultado = num1 * num2
        print("Resultado:", resultado)

    # Senão, se 'opcao' for igual a '4', divide (/):
    elif opcao == "4":
        # Não existe divisão por zero na matemática.
        # Comparamos com (==) se o segundo número é 0:
        if num2 == 0:
            print("Não é possível dividir por zero.")
        # Se não for zero, faz a conta normal:
        else:
            resultado = num1 / num2
            print("Resultado:", resultado)

    # 'else' significa 'senão' (qualquer outra opção):
    else:
        print("Operação inválida.")

    # Pergunta se quer fazer outra conta.
    # Guarda a nova resposta ('s' ou 'n') com (=).
    continuar = input("Deseja fazer outra operação? (s/n): ")

# Esta linha ficou encostada na margem esquerda,
# fora da repetição. Ela só aparece quando você
# responde 'n' e o programa termina.
print("Calculadora encerrada.")
