import math

tierce = tuple()

#for _ in range(3):
#    choix = int(input('Votre choix : '))
#    tierce += (choix, )
# print(tierce)

codes = tuple(range(ord('A'), ord('Z') + 1))
print(codes)

bonjour = tuple('bonjour')
print(bonjour)

carres = tuple(x**2 for x in range(1,11))
print(carres)

t = (x**2 for x in range(1,11))
print(type(t))
for e in t:
    print(e)

#retour de fonction
def min_et_max(tableau):
    return min(tableau), max(tableau)
#affectation multiple
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

#decompactage
langages = [('python', 'guido', 'van rossum'),
            ('java', 'james', 'gosling'),
            ('ocaml', 'xavier', 'leroy')]
for langage, prenom, nom in langages:
    print(f'{prenom.capitalize()} {nom.upper()} est un des pères du langage {langage.capitalize()}')

def distance(pt_a, pt_b):
    xa, ya = pt_a
    xb, yb = pt_b
    return math.sqrt((xa-xb)**2 + (ya-yb)**2)

mini, maxi = min_et_max([14,-5,11,42,8])
print(mini, maxi)

for indice, valeur in enumerate(codes):
    print(f'{valeur} a comme indice {indice}')

#nombre variable d'arguments
def somme(*args):
    total = 0
    for valeur in args:
        total += valeur
    return total
print(somme(1,2,3,4,5))
print(somme(1,2,3,4,6))
print(somme(5,5))