def gcd(a, b):
    if b == 0: 
        return a
    else:
        return gcd(b, a % b)  # Recursieve stap: gcd(b, rest)

x, y = 14, 12
print(f"De grootste gemene deler van {x} en {y} is: {gcd(x, y)}")
