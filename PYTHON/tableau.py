

fruits = ['pomme', 'mangue', 'orange']
print(fruits)

zeros = [0]*100
print(zeros)

codes = [ord(lettre) for lettre in 'ABCDEFJK']
print(codes)

carres = [x**2 for x in range(1,11)]
print(carres)

triangle = []
for i in range(1,11):
    triangle.append([1]*i)
print(triangle)

codes = list(range(ord('A'), ord('Z') + 1))
print(codes)

bonjour = list('bonjour')
print(bonjour)

#Accès
print(fruits[0])
print(fruits[-1])

#Parcourir
langages = ['python', 'java', 'ocaml']

for langage in langages:
    print(f'Qui a enventé {langage} ?')

entiers = [17,-4,1,-8,12]
for i in range(len(entiers)):
    entiers[i] = max(0,entiers[i])
print(entiers)

noms = ['Antoine', 'Lucie', 'Sophie']
ages = [37,33,31]

for i in range(len(noms)):
    print(f'{noms[i]} a {ages[i]} ans.')
