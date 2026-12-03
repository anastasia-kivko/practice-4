with open('input.txt', 'r') as f1:
    steps = [int(line.strip()) for line in f1 if line.strip()]

if len(steps) == 366:
    feb_days = 29
else:
    feb_days = 28

days_in_months = [31, feb_days, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
month_aver = []
cur_day_index = 0

for days in days_in_months:
    month_steps = steps[cur_day_index: cur_day_index+days]
    aver = sum(month_steps) / days
    month_aver.append(aver)
    cur_day_index += days

with open('output.txt', 'w') as f2:
    for average in month_aver:
        f2.write(f"{average}\n")