def rep_a(rep_a: str, a: int, b: int) :
    assert 2<=a<=36 and 2<=b<=36
    CHIFFRES = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    valeur = 0
    representation_base_a = rep_a.upper()


    # base a -> valeur entière
    for i in representation_base_a:
        chiffre = CHIFFRES.index(i)
        valeur = valeur * a + chiffre

    # valeur entière -> base b
    if valeur == 0:
        return '0'
    else:
        representation_base_b =""
        while valeur > 0:
            representation_base_b = CHIFFRES[valeur % b] + representation_base_b
            valeur = valeur // b
        return representation_base_b

print(rep_a("H", 18, 10))
print(rep_a("ABC", 16, 8))