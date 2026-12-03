with open('input.txt', 'r') as file, open('output.txt', 'w') as file2:
    s = ''
    for line in file:
        s += line[0]
    file2.write(s)