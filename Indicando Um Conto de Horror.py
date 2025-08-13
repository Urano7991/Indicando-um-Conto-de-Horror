#dar sujestao de conto do junji ito
#adicionar mais opçõess pra ter mais variaveis diferentes.

#0 and 0 = Rumores.                               0 and 1 = O Monstro de Madeira.  0 and 2 = Mortos de Amor.        0 and 3 = Garota Lesma.
#1 and 0 = As Egocêntricas Maldições de Souichi.  1 and 1 = Frankenstein.          1 and 2 = A mulher que sussura.  1 and 3 = Calafrios
#2 and 0 = O Professor de Souichi.                2 and 1 = Gola Rulê Vermelha.    2 and 2 = Gyo.                   2 and 3 = Glicerideos.
#3 and 0 = Yon & mu.                              3 and 1 = Balões no Ar.          3 and 2 = Suave Adeus.           3 and 3 = A Mulher das Costelas


contos0 = ["Rumores.", "O Monsto de Madeira.", "Mortos de Amor.", "Garota Lesma."]
contos1 = ["As Egocêntricas Maldições de Souichi.", "Frankenstein.", "A Mulher que Sussura.", "Calafrios."]
contos2 = ["O Professor de Souichi.", "Gola Rulê Vermelha.", " Gyo", "Glicerídeo."]
contos3 = ["Yon & Mu.", "Balões no Ar.", "Suave Adeus.", "A Mulher das Costelas."]

print ("Por qual conto do Junji Ito você deve começar")
print ("Você gosta do genero Horror?")

opcao = input ("0 - Sim., 1 - Não, mas quero tentar., 2 - Sou Obcecado!!, 3 - Tenho pavor mas posso dar uma chance")

print ("Qual você prefere?")

escolha = input ("0 - Comédia, 1 - Romance, 2 - Plotwist, 3 - Horror")

posicao = int(opcao)
posicao = int(escolha)


if opcao == "0" and escolha == "0":
    print("Seja bem vindo ao universo do Mestre comece por " + contos0[posicao])

if opcao == "0" and escolha == "1":
    print("Seja bem vindo ao universo do Mestre comece por " + contos0[posicao])

if opcao == "0" and escolha == "2":
    print("Seja bem vindo ao universo do Mestre comece por " + contos0[posicao])

if opcao == "0" and escolha == "3":
    print("Seja bem vindo ao universo do Mestre comece por " + contos0[posicao])  


if opcao == "1" and escolha == "0":
    print("Seja bem vindo ao universo do Mestre comece por " + contos1[posicao])

if opcao == "1" and escolha == "1":
    print("Seja bem vindo ao universo do Mestre comece por " + contos1[posicao])

if opcao == "1" and escolha == "2":
    print("Seja bem vindo ao universo do Mestre comece por " + contos1[posicao])

if opcao == "1" and escolha == "3":
    print("Seja bem vindo ao universo do Mestre comece por " + contos1[posicao])


if opcao == "2" and escolha == "0":
    print("Seja bem vindo ao universo do Mestre comece por " + contos2[posicao])

if opcao == "2" and escolha == "1":
    print("Seja bem vindo ao universo do Mestre comece por " + contos2[posicao])

if opcao == "2" and escolha == "2":
    print("Seja bem vindo ao universo do Mestre comece por " + contos2[posicao])

if opcao == "2" and escolha == "3":
    print("Seja bem vindo ao universo do Mestre comece por " + contos2[posicao])


if opcao == "3" and escolha == "0":
    print("Seja bem vindo ao universo do Mestre comece por " + contos3[posicao])

if opcao == "3" and escolha == "1":
    print("Seja bem vindo ao universo do Mestre comece por " + contos3[posicao])

if opcao == "3" and escolha == "2":
    print("Seja bem vindo ao universo do Mestre comece por " + contos3[posicao])

if opcao == "3" and escolha == "3":
    print("Seja bem vindo ao universo do Mestre comece por " + contos3[posicao])