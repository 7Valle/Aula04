print('''
[1] - Marketing
[2] - Financeiro
[3 a 5] - ADM
[6 a 9] - TI
[10 a 20] - Serviços Gerais
''')

codigo = int(input('\nEscolha uma opção: '))

match codigo:
    case 1:
        print('\nMarketing')
    case 2:
        print('\nFinanceiro')
    case 3 | 4 | 5:
        print('\nADM')
    case numero if 6 <= numero <= 9:
        print('\nTI')
    case numero if 10 <= numero <= 20:
        print('\nServiçõs Gerais')
    case _:
        print('Opção inválida')
print('Programa encerrado!')