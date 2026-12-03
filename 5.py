with open('input.txt', 'r') as f:
    nums = f.read().split()

try:
    a = int(nums[0])
    b = int(nums[1])
    c = int(nums[2])
    rez = a / b + c

except ValueError:
    rez = 'data error'
except ZeroDivisionError:
    rez = 'division by 0'

with open('output.txt', 'w') as f1:
    f1.write(str(rez))
