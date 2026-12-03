with open('input.txt', 'r') as file:
    try:
        n = int(file.readline().strip())
        lst = file.readlines()

        if n == len(lst):
            result = 'YES'
        else:
            result = 'NO'

    except ValueError:
        result = 'ERROR'

with open('output.txt', 'w') as f2:
    f2.write(result)