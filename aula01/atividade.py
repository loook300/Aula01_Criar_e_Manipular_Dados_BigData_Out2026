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


print('quantidade em estoque')
print(serie_estoque)


print('quantidade disponivel do 8ª Produto')
print (serie_estoque[9])


print('Quantidade do indice 20 até 30 ')
print(serie_estoque[20:31])

print('Quantidade dos produtos nas posiçoes 3 , 7 e 15')
print(serie_estoque[[3,7,15]])

print('10 unidades ao estoque de todos os produtos ')
print(serie_estoque + 10)

print('redução de 5 unidades ')
print(serie_estoque - 5 )

print('Estoque superior a 50 unidades')
print(serie_estoque[serie_estoque > 50 ])

print('produtos exatamente com 30 unidades em estoque')
print(serie_estoque[serie_estoque == 30 ])