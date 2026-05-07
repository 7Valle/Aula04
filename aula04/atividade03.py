print('''
[1] - Sul
[2] - Norte
[3] - Leste
[4] - Oeste
[5 a 6] - Nordeste
[7 a 9] - Sudeste
[10] - Centro-Oeste
[11] - Noroeste
''')

codigo = int(input('\n Digite o código de origem do produto: '))

match codigo:
    case 1:
        print('\nSul')
    case 2:
        print('\nNorte')
    case 3:
        print('\nLeste')
    case 4:
        print('\nOeste')
    case 6 | 5:
        print('\nNordeste')
    case n if 7 <= n <=9:
        print('\nSudeste')
    case 10:
        print('\nCentro-Oeste')
    case 11:
        print('\nNoroeste')
    case _:
        print('\nProduto importado')
print('\nPrograma encerrado!')