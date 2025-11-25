import math
while True:

    print ("--- BEM-VINDO ---")
    valor1 = float (input("insira o primerio valor: "))
    valor2 = float (input("Insira o segundo valor: "))

    class operacoesBasicas: 

        @staticmethod
        def adicao(a,b):
            resultado = (a + b)
            return resultado
            
        @staticmethod
        def sub(a,b):
            resultado = (a - b)
            return resultado
            
        @staticmethod
        def multi(a,b):
            resultado = (a * b)
            return resultado
            
        @staticmethod
        def div(a,b):
            if b == 0:
                print ("Não é divisível por 0!")
            else:
                return a / b
            
    class operacoesComplexas: 


        @staticmethod
        def op2grau(a,b,c):
            delta = b**2 - 4*a*c
            resultadox1= (-b + math.sqrt(delta)) / (a*2)
            resultadox2 = (-b - math.sqrt (delta)) / (a*2)

            print ("X1:{}\n""X2 {}".format(resultadox1, resultadox2))
        
          


        
    print ("------ESCOLHA A OPERAÇÃO BÁSICA------\n"


    "1 - ADIÇÃO\n" 
    "2 - SUBTRAÇÃO\n"
    "3 - MULTIPLICAÇÃO\n" 
    "4 - DIVISÃO\n"
    "5 - SAIR\n"
    "6 - PRÓXIMO")
    op=int(input(""))

    if op == 5:
        print ("---ENCERRANDO PROGRAMA...---")
        break
    if op == 6:
        print("---ESCOLHA A OPERAÇÃO---"
        "1 - EQ 1º GRAU\n"
        "2 - EQ 2º GRAU\n")

    opcoes = {
        1: operacoesBasicas.adicao,
        2: operacoesBasicas.sub,
        3: operacoesBasicas.multi,
        4: operacoesBasicas.div,
    }


    if op in opcoes:
        func = opcoes [op]
        resultado = func (valor1, valor2)
        

    print (resultado)

    print ("Sair? S/N")
    sair= input

    if sair.strip().upper() == 'S':
        print ("---ENCERRANDO PROGRAMA---")
        break
    else:
        
        continue










































































































































    ####meta###


