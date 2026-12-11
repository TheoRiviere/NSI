#fonction de lecture d'un fichier csv, stockée dans une liste de tuples
import csv


def lecture(fichier, delimiter, encodage='utf-8'):
    liste_donnees = []
    with open(fichier, 'r', encoding=encodage) as entree:
        for donnee in entree:
            liste_donnees.append(tuple(donnee.strip().split(delimiter)))
    return liste_donnees

#fonction de lecture d'un fichier csv, stockée dans un dictionnaire
def lecture(fichier, delimiter, encodage='utf-8'):
    liste_donnees = []
    with open(fichier, 'r', encoding=encodage) as entree:
        labels = entree.readline().strip().split(delimiter)
        for donnee in entree:
            liste_des_infos = donnee.strip().split(delimiter)
            d = {labels[index]:info for index, info in enumerate(liste_des_infos)}
            liste_donnees.append(d)
    return liste_donnees

#en utilisant la librairie CSV
def lecture(fichier, delimiter=';', encodage='utf-8'):
    with open(fichier, 'r', encoding=encodage) as csvFile:
        return list(csv.DictReader(csvFile, delimiter=delimiter))


L_PAYS = lecture('countries.csv')
L_VILLES = lecture('cities.csv')
argentine = [pays for pays in L_PAYS if pays['nom'] == 'Argentina']
print(argentine)

print(argentine[0]['capitale'])

def recherche(table, descripteur, valeur):
    return [e for e in table if e[descripteur] == valeur]

argentine = recherche(L_VILLES, 'nom', 'Argentina')
print(argentine)
pays_europeens = recherche(L_PAYS, 'continent', 'EU')
len(pays_europeens)

#combien de pays avec > 50 000 000 habitants
peuplés = [pays for pays in L_PAYS if int(pays['pop'])> 50000000]
len(peuplés)