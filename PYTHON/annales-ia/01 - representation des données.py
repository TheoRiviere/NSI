## Partie A
# Exercice 1

# 1 - 203 = en divisant succéssivement par deux puis en lisant les reste à l'envers 11001011
# B7 = 11x16 + 7 = 183 en base 10 et en base 2 10110111

# 2 - 8 bits en complément à deux 0000 0000, le bit de poid fort est le signe 0(positif) 1(négatif)
#  donc le nombre est noté sur 7 bits de -128 à 127.

# 3 - 45 vaut 00101101 sur 8 bits, on inverse les bits et on ajoute 1 donc -45 vaut 11010011

# 4 - 11100110 est signé négatif donc on inverse les bits et on ajoute 1 soit 00011010 = 16+8+2 = -26

# 5 - 01101011 + 00101110 = 10011001
# Si on l'interprète en complément à deux c'est un nombre négatif qui vaut -103. Hors les deux nombre de départs sont positifs, ce qui signifie qu'on a dépassé la capacité (overflow)

# Exercice 2

#

print(0.1 + 0.2)
