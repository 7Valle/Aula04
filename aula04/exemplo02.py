# Teste para duas situações
#setor A e tempo de casa minimo de 3 anos (18%)
#caso ao contrário (9%)
#Entradas

tempo = float(input('\nInforme o tempo de casa: '))
setor = input('\nInforme o setor: ').strip().upper() #.strip() corta os espaços, .upper() transforma a string em maiuscula
salario = float(input('\nInforme o salario: '))

if setor == 'A' and tempo >= 3:
    bonus = salario * 0.18
    salario_total = salario + bonus
    print(f'\nSalário R$ {salario:.2f}')
    print(f'Bônus de 18% R$ {bonus:.2f}')
    print(f'Novo salário R$ {salario_total:.2f}')
else:
    bonus = salario * 0.09
    salario_total = salario + bonus
    print(f'\nSalário R$ {salario:.2f}')
    print(f'Bônus de 9% R$ {bonus:.2f}')
    print(f'Novo salário R$ {salario_total:.2f}')