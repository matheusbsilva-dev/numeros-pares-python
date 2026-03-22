n = int(input('Digite um número: '))

npar = 0
spar = 0

for c in range(1, n + 1):
    if c % 2 == 0:
        spar += c
        npar += 1

print(f'A quantidade de números pares entre 1 e {n} é: {npar}')
print(f'A soma dos números pares é: {spar}')