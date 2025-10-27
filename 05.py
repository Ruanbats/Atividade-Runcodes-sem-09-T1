def num(n):
    resto = n % 5
    if resto == 0:
        r = 9 * n + 7
    elif resto == 1:
        if n % 2 == 0:
            r = "par"
        else:
            r = "ímpar"
    elif resto == 2:
        r = 5 * n**2 - 3 * n + 42
    elif resto == 3:
        r = n // 10
    elif resto == 4:
        r = n ** 2
    return r

def main():
    #Entrada de dados
    print('''Digite um número inteiro, para ser calculado o resto da divisão inteira por 5 (cinco).
A seguir, de acordo com o resultado da divisão, Descubra:

1- Se o resultado for igual a 0(zero), o resultado da equação 9n + 7, onde n é o valor lido;
2- Se o resultado for igual a 1 (um), se o valor lido é par ou ímpar;
3- Se o resultado for igual a 2 (dois), o resultado da equação 5n2 – 3n + 42, onde n é o valor lido;
4- Se o resultado for igual a 3 (três), a divisão inteira do valor lido por 10;
5- Se o resultado for igual a 4(quatro), o quadrado do valor lido;''')
    n = int(input())

    #Processamento
    res = num(n)

    #Saida de dados
    print(res)

if __name__ == '__main__':
    main()
        
