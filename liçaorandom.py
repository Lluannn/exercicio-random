import random

#Jogando moeda
#moeda = random.choice(['Cara','Coroa'])
#print(f"A moeda caiu em: {moeda}")

#Sorteio alunos
#sorteio_alunos = random.choice(['Luan','Helio','Godin','Caio','Arthur'])
#if sorteio_alunos =="Godin":
#else:
#    print(f"Parabens!!! {sorteio_alunos}")



#Rolando o dado 

#dado = random.randint(1,6)
#print(f"Voce tirou {dado}")

#Adivinhando o numero do dado

while True:
    dado2 = random.randint(1,6)
    escolha = int(input("Digite um numero de 1 a 5:"))
    if escolha == dado2:
            print(f"Parabens!! Voce acertou!! numero sorteado: {dado2}")
            
    else:
            print(f"Voce errou : (, Tente novamente! Numero sorteado: {dado2})")
