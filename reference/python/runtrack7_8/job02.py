def triangle(height):
    espace = height -1
    for i in range(height-1):
        print(' ' * espace + '/' + ' ' * i * 2 + '\\')
        espace -= 1
    print('/' + '_' * ((height * 2) - 2) + '\\')

triangle(10)