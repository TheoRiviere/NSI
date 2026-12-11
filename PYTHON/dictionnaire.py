from timeit import default_number

ville = {'nom':'lyon', 'population':51420, 'annee':2015}
print(ville)

ville2 = dict([('nom', 'bruxelles'), ('population', 17453)])
print(ville2)
ville2_complete = dict(ville2, annee=2011)
print(ville2_complete)

ville3 = dict(zip(['annee', 'population', 'nom'], [2019,1035000, 'berne']))
print(ville3)

points_visites = {(i,j): False for i in range(-1,2) for j in range(2)}
print(points_visites)

#manipuler un dictionnaire
print(ville['population'])
densite = ville.get('densite', None)
print(densite)
print(ville.get('nom', None))

ville4 = {'nom':'lausanne', 'population':51420, 'annee':2015}
ville4['annee'] = 2011
ville4['pays'] = 'Suisse'
print(ville4)

#Parcourir
anglais_français = {'one':'un', 'two':'deux'}
print(anglais_français)
for word in anglais_français:
    print(word)
for mot in anglais_français.values():
    print(mot)

for word, mot in anglais_français .items():
    print(f'{word} se dit {mot} en français')

#tester l'existence d'une clé
au_frigo = {'pomme':10, 'orange':5, 'mangue':0}
print('mangue' in au_frigo)
print(10 in au_frigo)