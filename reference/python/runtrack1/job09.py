prod1 = ["Lego", int(10), int(3)]

print('.')
print('Le produit', prod1[0], 'coute', prod1[1], '€, et est disponible en', prod1[2], 'exemplaires.')
print('.')
print('.')
print('.')
prod1[2] = prod1[2] + int(input('Combien de produits souhaitez vous acheter ? : '))
print('.')
prod1[1] = prod1[1] + (prod1[1] * 0.1)
print('Le produit', prod1[0], 'coute', prod1[1], '€, et est disponible en', prod1[2], 'exemplaires.')
