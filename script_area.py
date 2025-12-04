#!/usr/bin/env python3

total = 0

cnotas = 0

while cnotas <= 10:
    try:
        u_input = input("Digite a nota número {}".format(cnotas+1))
        if float(u_input)>=0 and float(u_input) <= 10:    
            total = total + float(u_input)
            cnotas += 1
        else:
            print("As notas dever ter valores entre 0 e 10")
    except ValueError:
        print("Insira valores numéricos válidos!")

media = total/10

print("A média da turma foi: {}".format(media))
