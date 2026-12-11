## Partie A --------------------------------------------------------------------------------------------------------------------
adn="ATCGTACGT"

print(adn)
print(type(adn))
print(type(len(adn)))
print(adn[1:6])

def occurrences(adn):
    dictionnaire = {"A":0, "T":0, "C":0, "G":0}
    for caractere in adn:
        dictionnaire[caractere] += 1
    return dictionnaire

print(occurrences(adn))


def appartient(codon: str, adn: str):
    return codon in adn

print(appartient("TCG", "ATCGTACGT"))
print(appartient("TCA", "ATCGTACGT"))


def codons(adn: str):
    result = []
    for i in range(len(adn)-2):
        codon = adn[i:i+3]
        if codon not in result:
            result.append(codon)
    return result

#def codons(adn: str):
#    tous = (adn[i:i+3] for i in range(len(adn)-2))
#    return list(dict.fromkeys(tous))
print(codons("ATCGTACGT"))

## Partie B --------------------------------------------------------------------------------------------------------------------
from random import choice
print(choice(["ada","bob","eve","anna"]))

nucleotides = ['A','T','C','G']
def generate(n: int):
    resultat = ""
    for i in range(n):
        codon = ""
        for _ in range(3):
            codon += choice(nucleotides)
        resultat = resultat + codon
    return resultat

print(generate(5))

def mystere(adn: str):
    n = len(adn)
    a, c, g, t = (0,0,0,0)
    i = n-1
    while i >=0:
        if adn[i] == 'A':
            a += 1
        elif adn[i] == 'C':
            c += 1
        elif adn[i] == 'G':
            g += 1
        elif adn[i] == 'T':
            t += 1
        i -= 1
    return [100*a/n, 100*c/n, 100*g/n, 100*t/n]

# La fonction mystère se termine car la condition while se termine lorsque i devient négatif, hors à chaque tour du while on décrémente i, la fonction va forcément finir par se terminer avec une complexité n.
result = (mystere("AAATGGC"))

# On parcourt la chaine de caractère adn, a,c,g et t valent tous 0
# Tour 1 adn[i] vaut A
# on passe dans le if adn[i]=='A', et on incrémente a ce qui donne a,c,g,t=(1,0,0,0)
# Tour 2 et 3 adn[i] vaut aussi A
# on passe dans le if adn[i]=='A', et on incrémente deux fois a ce qui donne a,c,g,t=(3,0,0,0)
# Tour 4 adn[i] vaut T
# on passe dans le elif adn[i]=='T', et on incrémente t ce qui donne a,c,g,t=(3,0,0,1)
# Tour 5 et 6 adn[i] vaut G
# on passe dans le elif adn[i]=='G', et on incrémente g ce qui donne a,c,g,t=(3,0,2,1)
# Tour 7 adn[i] vaut C
# on passe dans le if adn[i]=='C', et on incrémente c ce qui donne a,c,g,t=(3,1,2,1)
# Pour finir on renvoie un 4-uplet qui contient les pourcentage de l'adn pour chaque nucléotide en faisant 100*nucleotide/n.

# Si on additionne chaque nombre du 4-uplet, on obtiendra bien 100(%) de l'adn de départ
# On pourrait renommer cette fonction mystere en pourcentages_nucleotides(adn)

#Partie C --------------------------------------------------------------------------------------------------------------------

def transcrypt(adn):
    return adn.replace('T','U')

print(transcrypt("ATGCTA"))
#AUGCUA

acid_amin = ({
    "gly":["GGU","GGC","GGA","GGG"],
    "pro":["CCU", "CCC", "CCA", "CCG"],
    "ala":["GCU","GCC","GCA","GCG"],
    "val":["GUU","GUC","GUA","GUG"],
    "leu":["UUA", "UUG", "CUU", "CUC", "CUA", "CUG"],
    "met":["AUG"]})

# acide_amin('leu') renvoie ["UUA", "UUG", "CUU", "CUC", "CUA", "CUG"]

def arn_vers_acid_amin(arn):
    result = []
    for i in range(len(arn)-2):
        codon = arn[i:i+3]
        if codon in ["UAA", "UAG", "UGA"]:
            result.append("*")
            break
        for acid in acid_amin:
            if codon in acid_amin[acid]:
                result.append(acid)
    return result

# arn_vers_acid_amin("AUGUUUUGA") renvoie ["met", "cys", "val", "phe", "phe", "leu", "*"]

def spectre(adn):
    return list((adn[i:i+3] for i in range(len(adn)-2)))

print(spectre("ATACTACTA"))
# le spectre de "ATACTACTA" est ['ATA', 'TAC', 'ACT', 'CTA', 'TAC', 'ACT', 'CTA']

spectre_enonce = spectre("ATACTACTA")
def ordonne_spectre(spectre):
    return sorted(spectre)

print(ordonne_spectre(spectre_enonce))

# Dans le pire des cas, la complexité de ma fonction ordonne_spectre est n au carré