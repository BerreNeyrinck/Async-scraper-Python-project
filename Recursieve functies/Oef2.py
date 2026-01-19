# Een recursieve definitie van het nde Fibonacci getal fib(n) zegt dat fib(n)
# gelijk is aan fib(n-1) + fib(n-2). fib(1) en fib(2) zijn beide 1. Schrijf een recursieve
# functie die je kunt aanroepen met een integer argument n die het nde Fibonacci getal re-
# tourneert.
level = 0
def fib(n, level):
    print(f"zoek getal {n}")
    print(f"leve: {level}")
    if n == 1 or n == 2:
        return 1
    else:
        return fib(n - 1, level +1) + fib(n - 2, level+1)

n = 5
print(f"Het {n}de Fibonacci-getal is: {fib(n, level)}")

