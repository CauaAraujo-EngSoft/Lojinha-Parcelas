# Mensagem de boas vindas, com meu nome e sobrenome
print('Boas-vindas a lojinha do Cauã Araujo de Andrade, aonde sua compra fica ainda mais interessante!')

# Entrada de com input para adicionar o valor do pedido e número de parcelas
valorDoPedido = float(input('Digite o valor do seu pedido: R$ '))
quantidadeParcelas = int(input('Digite a quantidade de parcelas: '))

# Adicionada a variável juros e seu valor
juros = 0

# Com a utilização de 'if','elif' e 'else' temos as definições de juros com base na quantidade de parcelas
if quantidadeParcelas < 4:
    juros = 0
elif quantidadeParcelas >= 4 and quantidadeParcelas < 6:
    juros = 4
elif quantidadeParcelas >= 6 and quantidadeParcelas < 9:
    juros = 8
elif quantidadeParcelas >= 9 and quantidadeParcelas < 13:
    juros = 16
else:
    juros = 32

# Conversão da taxa de juros em valor decimal
juros = juros / 100

# Cálculo do valor das parcelas
if quantidadeParcelas > 0:
    valorDaParcela = (valorDoPedido * (1 + juros) / quantidadeParcelas)
else:
    valorDaParcela = 0
    print('A quantidade de parcelas deve ser maior que zero!')

# Cálculo total dos valores parcelados
valorTotalParcelado = valorDaParcela * quantidadeParcelas

# Apresentação do resumo final de parcelamento
print('--- Resumo final do Parcelamento ---')
print(f'O valor de cada parcela ficou: R$ {valorDaParcela:.2f}')
print(f'Valor total: R$ {valorTotalParcelado:.2f}')
