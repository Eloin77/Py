# Criando um dicionário para armazenar informações de um aluno
aluno = {
    "nome":"Marcos",
    "idade": 18 ,
    "altura" : 1.77
}
# Exibindo todos os dados do aluno
print (aluno)



# Criando uma variável que armazena um número do tipo inteiro
numero = 10

# Exibindo o valor da variável e seu tipo
print (numero)
print (type(numero))



# Usando input para receber dados do usuário e o flaot para converter o valor recebido em um número decimal
nota1 = float(input("Digite a primeira nota: ")) 
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# Exibindo as notas recebidas do usuário
print("Nota 1: ", nota1)
print("Nota 2: ", nota2)
print("Nota 3: ", nota3)



# Verificando se o número é par ou ímpar
numero = int(input("Digite um número: "))

if numero % 2 == 1:
    print("O número é ímpar")
else:
    print("O número é par")



# Verificando qual é o maior número entre três números
n1 = int (4)
n2 = int (9)
n3 = int (2)

if n1 > n2 and n1 > n3:
    print("O maior número é: ", n1)
elif n2 > n1 and n2 > n3:
    print("O maior número é: ", n2)
else:
    print("O maior número é: ", n3)



# Calculando a soma de dois números recebidos do usuário
numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

somar = (numero1 + numero2)

print("A soma dos números é: ", somar)



# Calculando a idade do usuário daqui a 5 anos
idade = int(input("Digite sua idade: "))
somar = idade + 5

print("Sua idade daqui a 5 anos será: ", somar ,"anos")


# Calculando a média de três notas recebidas do usuário e verificando se o aluno foi aprovado ou reprovado
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

if media >= 6:
    print("Aprovado com média: ", media)
else:
    print("Reprovado com média: ", media)



# Criando um loop while que conta de 1 a 10
contar = 0
while contar < 10:
    contar += 1
    print("Contando: ", contar)



# Criando um loop for que conta de 0 a 10
for i in range(11):
    print(i)



# Criando um loop for que calcula a soma de 1 + i, onde i varia de 0 a 10
somar = 0
for i in range(11):
    somar = 1 + i
print("A soma de 1 + ", i, " é: ", somar)