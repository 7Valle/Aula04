#Compras acima de R$ 250,00 e forma de pagamento no pix, desconto de 16%
#Perguntar ao usuário valor da compra e forma de pagamento

compra = float(input('\nInforme o valor da compra: '))
pagamento = input('\nInforme a forma de pagamento: ').strip().upper()
# pagamento = pagamento.upper()
if compra > 250 and pagamento == 'PIX':
    desconto = compra * 0.16
    total = compra - desconto
    print(f'\nSubtotal R$ {compra:.2f}, desconto 16% R$ {desconto:.2f}, total R$ {total:.2f} ')
else:
    print(f'\nTotal R$ {compra:.2f}')