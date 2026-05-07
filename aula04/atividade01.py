salario = float(input('\nInforme o valor do seu salário: '))
vendas = float(input('\nInforme o valor total de vendas realizadas: '))
b1 = 100
b2 = 20
if vendas > 1000:
    print(f'\nSalário base R$ {salario}, bônus R$ {b1}, total R$ {salario + b1:.2f}. ')
else:
    print(f'\nSalário base R$ {salario}, bônus R$ {b2}, total R$ {salario + b2:.2f}')
