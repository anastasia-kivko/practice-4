import os
with open('input.txt', 'r') as f:
    lines = f.readlines()
os.makedirs('simple', exist_ok=True)

final_lines = lines[1::2]
with open('simple/output.txt', 'w') as f:
    for line in final_lines:
        f.write(line)