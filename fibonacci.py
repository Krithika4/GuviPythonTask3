n = 7

fib = lambda a, b: a + b

a, b = 0, 1
series = [a, b]

for i in range(n - 2):
    c = fib(a, b)
    series.append(c)
    a, b = b, c

print(series)