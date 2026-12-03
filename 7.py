with open('input.txt', 'r') as f:
    lines = f.readlines()
lines_without100 = [line for line in lines if line.strip() != '100']

with open('output.txt', 'w') as f:
    for line in lines_without100:
        f.write(line)