with open('input.txt', 'r') as f, open('output', 'w') as file:
    f_lst = f.readlines()
    for i in range(0, len(f_lst)):
        if len(f_lst[i].rstrip('\n')) > 20:
            file.write(f_lst[i])