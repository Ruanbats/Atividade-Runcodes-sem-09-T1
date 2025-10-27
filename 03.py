def b_h(n1, n2):
    if n1 == n2:
        resultado = "É um QUADRADO"
    else:
        p = 2 * (n1 + n2)
        a = n1 * n2
        resultado = f"Não é um quadrado, o retângulo possuí o perímetro e a área, respectivamente, igual a : {p} - {a}"
    return resultado

def main():
    #Entrada de dados
    print("Digite dois valores, para corresponder à base e a altura de um retângulo. Para descobrir se é um quadrado ou não")
    print("Base:")
    b = int(input())
    print("Altura:")
    h = int(input())

    #Processamento
    res = b_h(b, h)

    #Saida de dados
    print(res)

if __name__ == '__main__':
    main()
