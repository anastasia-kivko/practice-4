with open('input.txt', 'r') as f:
    file = f.read()
rez = file.upper()

with open('output.txt', 'w') as file:
    file.write(rez)