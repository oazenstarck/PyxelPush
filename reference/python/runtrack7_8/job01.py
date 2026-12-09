def ladder(width, height):
    norm_width = width - 2
    norm_height = height - 2
    print('|' + '-' * norm_width + '|')
    for i in range(norm_height):
        print('|' + ' ' * norm_width + '|')
    print('|' + '-' * norm_width + '|')

ladder(20, 7)