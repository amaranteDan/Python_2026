# Variáveis em Python usando PEP 8
Vamos trabalhar com variáveis em Python seguindo estritamente as boas práticas definidas pela **PEP 8**.

## Nomeando variaveis
- **Variaveis devem seguir o padrão snake_case**
- **Variaveis devem ter nomes descritivos**
- **Variaveis devem ter nomes curtos**

Exemplos: 
- O primeiro exemplo é uma boa prática
- a1 = Apesar de ter número e não ser descritivo, é curto e segue o padrão snake_case
- velocidade = Apesar de ser descritivo, não é curto e não segue o padrão snake_case
- velocidade90kmh = Apesar de ser descritivo e seguir o padrão snake_case, não é curto
- salario_medio = Apesar de ser descritivo e seguir o padrão snake_case, não é curto
- aceita acentuação mas não é recomendado
- _b O sublinha(_) é aceito em nomes de variáveis, mesmo no inicio
- 1a não é aceito pois começa com número
- @a não é aceito pois começa com @

## Tipos de variáveis
Python possui 4 tipos de variáveis:
- **int**: números inteiros
- **float**: números decimais
- **str**: strings
- **bool**: booleanos

## Variaveis numericas exemplos:

- 1_000_000 é aceito, mas não é recomendado
- 1e6 é aceito, mas não é recomendado
- 1E6 é aceito, mas não é recomendado


## Variaveis e entrada de dados

É possivel trabalha com a base binária, octal e hexadecimal:
- 0b10101010
- 0o10101010
- 0x10101010

Exemplos

a = 0b11 # Base 2 binária
b = 0o11 # Base 8 octal
c = 0x11 # Base 16 hexadecimal

# Declarando os valores que você mencionou
a = 0b11  # Binário (1*2^1 + 1*2^0) = 3 em decimal
b = 0o11  # Octal   (1*8^1 + 1*8^0) = 9 em decimal
c = 0x11  # Hexa    (1*16^1 + 1*16^0) = 17 em decimal

# 1. Exibindo o valor decimal de cada um
print(a)  # Saída: 3
print(b)  # Saída: 9
print(c)  # Saída: 17

# 2. Fazendo operações matemáticas entre bases diferentes
resultado = a + b + c  # 3 + 9 + 17
print(resultado)  # Saída: 29

## Variaveis do tipo logico

- True
- False

Operadores relacionais:
== # igual a
!= # diferente de
> # maior que
< # menor que
>= # maior ou igual a
<= # menor ou igual a

##Operadores logicos:
and # e
or  # ou
not # não

# 3.4 Variavel string
- É possivel concatenar strings com o operador +
- É possivel repetir strings com o operador *
- É possivel fatiar strings com o operador []
- É possivel formatar strings com f-strings
- É possivel verificar o tamanho de uma string com o operador len()
