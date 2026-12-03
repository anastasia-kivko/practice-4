days_in_months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

with open('input.txt', 'r') as f:
    lines = [line.strip() for line in f if line.strip()]

cur_day, cur_month = map(int, lines[0].split('.'))
current_days = sum(days_in_months[:cur_month - 1]) + cur_day

n = int(lines[1])

with open('output.txt', 'w') as f2:
    for i in range(2, 2 + n):
        cell_num, start_date = lines[i].split()
        st_day, st_month = map(int, start_date.split('.'))
        start_days = sum(days_in_months[:st_month - 1]) + st_day
        if current_days - start_days > 3:
            f2.write(f'{cell_num}\n')