#Sem repetição 
#a = int(input('Informe um número inteiro: '))
#print(a)

#a += 1 
#a += 1 

#print(a)

#Estutura FOR (com iterável)

texto = input('Informe um texto: ')
VOGAIS = 'AEIOU'

for letra in texto:
    if letra.upper() in VOGAIS:
        print(letra, end='')
else:
    print()
    print('Executa no final do laço')