multiplicateur = int(input('Entrez un entier supérieur à zéro (N) : '))
print('Table de multiplication de', multiplicateur, ': ')
for i in range(1, 11):
    print(multiplicateur, 'x', i, '=', multiplicateur*i)