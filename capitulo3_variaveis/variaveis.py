# Criando uma variável
nome = "Daniel"
idade = 44
altura = 1.75
peso = 92


print(type(nome))
print(type(idade))
print(type(altura))
print(type(peso))
print(idade.bit_length()) # Retorna a quantidade de bits necessários para representar o número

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

print("*****Converter Binário, Octal e Hexadecimal*****")

numero_decimal = 25

print(bin(numero_decimal))
print(oct(numero_decimal))
print(hex(numero_decimal))

# Usando f-strings para formatar a saída
print(f"Decimal: {numero_decimal}")
print(f"Binário: {bin(numero_decimal)}")
print(f"Octal: {oct(numero_decimal)}")
print(f"Hexadecimal: {hex(numero_decimal)}")

# Saída formatada sem prefixos (b', 0o, 0x')
print(f"Binário (sem prefixo): {bin(numero_decimal)[2:]}")
print(f"Octal (sem prefixo): {oct(numero_decimal)[2:]}")
print(f"Hexadecimal (sem prefixo): {hex(numero_decimal)[2:]}")