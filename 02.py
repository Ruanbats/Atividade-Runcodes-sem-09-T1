def valores(n1, n2, n):
    if n == 1:
        op = (n1 + n2)
    elif n == 2:
        op = (n1 - n2)
    elif n == 3:
        op = (n1 * n2)
    elif n == 4:
        op = (n1 / n2)
    return op

def main():
    #Entrada de dados
    print('''Digite dois valores, e escolha uma das opções para ser realizado uma operação:
1- Adição
2- Subtração
3- Multiplicação
4- Divisão''')
    print("Primeiro número:")
    n1 = float(input())
    print("Segundo número:")
    n2 = float(input())
    print("Escolha uma das opções: 1, 2, 3 ou 4")
    n = int(input())

    #Processamento
    operacao = valores(n1, n2, n)

    #Saida de dados
    print (f"O resultado da operação é igual a {operacao}")

if __name__ == '__main__':
    main()
