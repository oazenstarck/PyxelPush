def tapis(length):
    espace = length - 1
    offset = 0
    print('+' + '-' * length + '+')
    for i in range(length):
        print('[' + '#' * espace +  ' ' + '#' * offset +']')
        espace -= 1
        offset += 1
    print('+' + '-' * length + '+')

tapis(10)