#while True:
#    numero = int(input('Informe um número: '))

#    if numero == 10: 
#        break 
    
#    print(numero)

# Exemplo com o FOR

for numero in range(100):
    
    if numero == 12:
        continue #variacao do break (nao quer exibir o numero 12, por exemplo)
    
    print(numero, end=' ')