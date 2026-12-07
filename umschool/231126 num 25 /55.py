def is_prime(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    d = 3
    while d * d <= x:
        if x % d == 0:
            return False
        d += 2
    return True


def solve():
    found = 0
    n = 200001

    while found < 5:
        divisors = []

        d = 2
        while d * d <= n:
            if n % d == 0:
                divisors.append(d)
                if d != n // d:
                    divisors.append(n // d)
            d += 1

        if len(divisors) >= 2:
            divisors.sort(reverse=True)
            if is_prime(divisors[0]) and is_prime(divisors[1]):
                print(divisors[0], divisors[1])
                found += 1

        n += 1


if __name__ == "__main__":
    solve()