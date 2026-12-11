import os
for row in os.listdir('/input'):
    number, number, number, *rows = open('/input/' + row).read().split()
    for start in range(0, int(number)):
        rows = [''.join(f"...#{count}....."[sum(row.count('#', value and value - 1, value + 2) for row in rows[number and number - 1:number + 2])] for value, count in enumerate(line)) for number, line in enumerate(rows)]
    open('/output/' + row[:-2] + 'out', 'w').write('\n'.join(rows))