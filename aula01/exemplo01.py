# pip install pandas
import pandas as pd

salarios = [
    1650.00, 1850.00, 2100.00, 2300.00, None,
    2800.00, 3200.00, 2500.00, 1750.00, 3500.00,
    4200.00, 3900.00, 2750.00, 3100.00, 4500.00,
    5200.00, 5000.00, 3600.00, 2900.00, 6100.00,
    5500.00, 6800.00, 7200.00, 4100.00, 3300.00,
    8500.00, 7600.00, 5900.00, 9200.00, 5000.00,
    10500.00, 7800.00, 8900.00, 11500.00, 9700.00,
    12500.00, 10800.00, 13500.00, 8200.00, 14500.00,
    16000.00, 5000.00, 17500.00, 13200.00, 19000.00,
    22000.00, 15500.00, 25000.00, 18000.00, 30000.00
]

# print(salarios[0:5])    # imprime os 5 primeiros elementos da lista
# print(salarios[5:])     # imprime todos os elementos a partir do índice 5
# print(salarios[6:10])   # imprime os elementos do índice 6 ao 9

serie_salarios = pd.Series(salarios)
# print(serie_salarios)

# imprimir índices específicos
# print('\nÍndices específicos:')
# print(serie_salarios[4])     # imprime o elemento do índice 4
# print(serie_salarios[0:5])    # imprime os 5 primeiros elementos da série
# print(serie_salarios[5:10])   # imprime os elementos do índice 5 ao 9
# print(serie_salarios[[5, 10, 13]])  # imprime os elementos dos índices 5, 10 e 13

# operações com a série -> acrescentar 220 em todos os elementos da série
print('\nAcrescentando 220 a cada elemento da série:')
serie_salarios = serie_salarios + 220
# print(serie_salarios)

print('\nCalculando vale-transporte (6% do salário):')
vale_transporte = serie_salarios * 0.06
# print(vale_transporte)

print('\nCalculando salário líquido (salário - vale-transporte):')
salario_liquido = serie_salarios - vale_transporte
print(salario_liquido)

# Aplicar filtros na série
print('\nFiltrando salários líquidos maiores que 10000:')
filtro = salario_liquido > 10000
print(salario_liquido[filtro])
# outra forma, sem guardar o filtro em uma variável
print('\nFiltrando salários líquidos maiores que 10000 (outra forma):')
print(salario_liquido[salario_liquido > 10000])