investissement = 5000
apy = 10
print('Gain annuel : ', int(investissement * (apy / 100)))
print('.')
print('.')
investissement = investissement + 5000
apy = apy + 2
print('Nouveau gain annuel : ', int(investissement * (apy / 100)))
print('.')
print('.')
investissement = investissement - int(investissement * 0.10)
apy = apy - 1
print("L'investissement correspond maintenant à", investissement)
print('.')
print('Nouveau gain annuel après retrait : ', int(investissement * (apy / 100)))
