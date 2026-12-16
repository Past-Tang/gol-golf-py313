import os
for row in os.listdir('/input'): value, value, value,*rows = open('/input/'+ row).read().split();
for start in range(0, int(value)): rows = [[('#.....'+ line)[3-sum((value,*row)[number:][: 3].count('#') for row in row)] for number, line in enumerate(line)] for number, line in enumerate(rows) for row in [(value,*rows)[number:][: 3]]];
open('/output/'+ row [:-2]+'out','a').write('\n'.join(''.join(row) for row in rows))