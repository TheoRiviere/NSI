CHIFFRES = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def representation_fractionnaire(val: float, base=2, longueur=128):
    """Renvoie la représentation en base `base` de 0 <= val < 1 :
    exacte, périodique '0.prefixe(periode)', ou approchée et terminée par '+'."""
    if val == 0:
        return "0.0"

    chiffres = ""        # chiffres obtenus après la virgule
    deja_vus = {}        # partie fractionnaire -> position du chiffre qu'elle produit

    while True:
        if val == 0:                         # développement fini : valeur exacte
            return "0." + chiffres
        if val in deja_vus:                  # valeur déjà rencontrée : période trouvée
            debut = deja_vus[val]
            return "0." + chiffres[:debut] + "(" + chiffres[debut:] + ")w'"
        if len(chiffres) == longueur:        # trop long : valeur approchée
            return "0." + chiffres + "+"

        deja_vus[val] = len(chiffres)
        val = val * base
        chiffre = int(val)                   # partie entière = chiffre suivant
        chiffres = chiffres + CHIFFRES[chiffre]
        val = val - chiffre                  # on garde la partie fractionnaire

print(representation_fractionnaire(0.0, 20))
print(representation_fractionnaire(0.1, 5))
print(representation_fractionnaire(0.1, 20))
print(representation_fractionnaire(1/3, 10, 20))

