def valores(n1, n2, n3):
    dif1 = abs(n1 - n2)
    dif2 = abs(n1 - n3)
    if dif1 < dif2:
        diferenca = dif1
    elif dif2 < dif1:
        diferenca = dif2
    else:
        diferenca = dif1
    return diferenca

def main():
    #Entrada de dados
    print("Digite três valores inteiros")
    print("Primeiro valor:")
    n1 = int(input())
    print("Segundo valor:")
    n2 = int(input())
    print("Terceiro valor:")
    n3 = int(input())

    #Processamento
    dif = valores(n1, n2, n3)

    #Saida de dados
    print(f"O valor da menor diferença com relação ao primeiro número é igual a {dif}")

if __name__ == '__main__':
    main()
        
