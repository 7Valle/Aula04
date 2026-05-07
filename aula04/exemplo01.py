tempo_casa = float(input('\nTempo de casa? '))

if tempo_casa >= 5:
    print(f'\nBônus')
else:
    print(f'\nNão têm bônus')

#-----------------------------
#Verifique o consumo do carro
#Se o consumo for maior que 12Km/L - Carro Econômico
#Menor que 12Km/L - Não econômico

distancia = float(input('\nInforme a distância percorrida (km): '))
combustivel = float(input('\nCombustível gasto (litros): '))

consumo = distancia / combustivel

if consumo >= 12:
    print(f'\nO veículo é econômico! Consumo de {consumo}Km/L.')
else:
    print(f'\nO veículo não é econômico! Consumo de {consumo}Km/L.')