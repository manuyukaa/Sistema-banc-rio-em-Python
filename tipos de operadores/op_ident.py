curso = "Curso de python"
nome_curso = curso 
saldo, limite = 200, 200 

print(curso is nome_curso) #mesma região de memória 

print(curso is not nome_curso)

print(saldo is limite)


saldo2 = 1000 
limite2 = 500 

print(saldo2 is limite2)
print(saldo2 is not limite2)