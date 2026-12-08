import pandas as pd
# pip install openpyxl para arquivos .xlsx e .xls

df_vendas = pd.read_excel('./aula01/vendas_eletronicos.xlsx')
print(df_vendas.head(10))

print('\nMaior faturamento total:')
print(df_vendas['Faturamento Total (R$)'].max())

print('\nProduto com maior faturamento total:')
print(df_vendas.loc[df_vendas['Faturamento Total (R$)'].idxmax()])

print('\nMenor faturamento total:')
print(df_vendas['Faturamento Total (R$)'].min())

print('\nMédia do faturamento total:')
print(df_vendas['Faturamento Total (R$)'].mean())

print('\nTotal de faturamento de todos os produtos:')
print(df_vendas['Faturamento Total (R$)'].sum())

print('\nProdutos com faturamento total acima da média:')
print(df_vendas[df_vendas['Faturamento Total (R$)'] > df_vendas['Faturamento Total (R$)'].mean()])