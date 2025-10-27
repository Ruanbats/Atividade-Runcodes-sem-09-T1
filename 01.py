def tres(n1, n2, n3):
    if n1 == n2 == n3:
        msg = "Todos os valores são iguais"
    elif n1 == n2 or n1 == n3 or n2 == n3:
        msg = "Existem dois valores iguais e um diferente"
    else:
        msg = "Todos os valores são diferentes"
    return msg

def main():
    #Entrada de dados
    print("Digite três números inteiros:")
    print("Primeiro número:")
    n1 = int(input())
    print("Segundo número:")
    n2 = int(input())
    print("Terceiro número:")
    n3 = int(input())

    #Processamento
    mensagem = tres(n1, n2, n3)

    #Saida de dados
    print(mensagem)

if __name__ == '__main__':
    main()
