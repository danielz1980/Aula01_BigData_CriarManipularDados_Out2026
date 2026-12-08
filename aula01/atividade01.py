import pandas as pd

estoque = [
    25, 48, 12, 35, 60,
    18, 42, 15, 75, 30,
    55, 20, 90, 10, 38,
    65, 45, 28, 80, 50,
    32, 70, 15, 95, 40,
    22, 58, 50, 100, 18,
    45, 62, 25, 85, 30,
    55, 12, 75, 42, 68,
    20, 90, 35, 48, 110,
    15, 52, 28, 72, 40
]

serie_estoque = pd.Series(estoque)

# 1. Imprimir todos os elementos da série
print('\nTodos os elementos da série:')
print(serie_estoque)

# 2. Imprimir a quantidade do 8º elemento da série
print('\nQuantidade do 8º elemento da série:')
print(serie_estoque[7])

# 3. Imprimir os elementos do índice 20 ao índice 30 da série
print('\nElementos do índice 20 ao índice 30 da série:')
print(serie_estoque[20:31])

# 4. Imprimir os elementos nas posições 3, 7 e 15 da série
print('\nElementos nas posições 3, 7 e 15 da série:')
print(serie_estoque[[2, 6, 14]])

# 5. Acrescentar 10 unidades a cada elemento da série e imprimir o resultado
print('\nAcrescentando 10 unidades a cada elemento da série:')
serie_estoque = serie_estoque + 10
print(serie_estoque)

# 6. Reduzir 5 unidades de cada elemento da série e imprimir o resultado
print('\nReduzindo 5 unidades de cada elemento da série:')
serie_estoque = serie_estoque - 5
print(serie_estoque)

# 7. Filtrar e imprimir os elementos da série que são maiores que 50
print('\nFiltrando elementos da série que são maiores que 50:')
serie_filtrada_50 = serie_estoque[serie_estoque > 50]
print(serie_filtrada_50)

# 8. Filtrar e imprimir os elementos da série que são iguais a 30
print('\nFiltrando elementos da série que são iguais a 30:')
serie_filtrada_30 = serie_estoque[serie_estoque == 30]
print(serie_filtrada_30)