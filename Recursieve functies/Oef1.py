# Een recursieve definitie van het nde Fibonacci getal fib(n) zegt dat fib(n)
# gelijk is aan fib(n-1) + fib(n-2). fib(1) en fib(2) zijn beide 1. Schrijf een recursieve
# functie die je kunt aanroepen met een integer argument n die het nde Fibonacci getal re-
# tourneert.

def fib(n):
    if n <= 0:
        raise ValueError("n moet een positieve integer zijn")
    if n == 1 or n == 2:
        return 1
    else:
        return print(fib(n - 1) + fib(n - 2))

n = 12
print(f"Het {n}de Fibonacci-getal is: {fib(n)}")

