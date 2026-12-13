import os
for row in os.listdir('/input'): number, number, n, *rows = open('/input/'+row).read().split();
for start in range(0, int(n)): rows = [''.join(('#.....'+line)[3-sum(('/'+row)[number:][: 3].count('#') for row in row)]
    for number, line in enumerate(line)) for number, line in enumerate(rows) for row in [(n, *rows)[number:][: 3]]];
open('/output/'+row [:-2]+'out','a').write('\n'.join(rows))