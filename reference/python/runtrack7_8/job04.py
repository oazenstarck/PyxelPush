def cesar(message, offset):
    alphabet = 'abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz'
    offset = offset % 26
    message_code = ''
    for i in range(len(message)):
        index = 0
        for j in range(len(alphabet)):
            if message[i] == alphabet[j]:
                index = j
                break
        message_code += alphabet[index + offset]
    print(message_code)

cesar('z', 27)