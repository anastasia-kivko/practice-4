with open('input.txt', 'r') as f, open('output.txt', 'w') as file:
    rez = f.readlines()
    for i in range(0, len(rez)):
        if rez[i][:1].upper() =='A':
            file.write(rez[i])