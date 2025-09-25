#sum of prime numbers
sum_primes = 0
for n in range(2, 501):
    for i in range(2, n):
        if n % i == 0:
            break
    else:
        sum_primes += n

    print(Sum =", sum_primes") 



















