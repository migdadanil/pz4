import time
import logging

logging.basicConfig(level=logging.INFO)

# Итеративная функция
def fib_iter(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

# Рекурсивная функция
cache = {}

def fib_rec(n):
    if n in cache:
        return cache[n]
    if n == 0:
        result = 0
    elif n == 1:
        result = 1
    else:
        result = fib_rec(n - 1) + fib_rec(n - 2)
    cache[n] = result
    return result

# Замер времени
def measure(func, n):
    start = time.time()
    res = func(n)
    end = time.time()
    logging.info(f"{func.__name__}({n}) = {res} | время: {end - start:.6f} секунд")
    return res

# Сумма списка с вложенными списками
def sum_nested(lst):
    total = 0
    for x in lst:
        if type(x) is list:
            total += sum_nested(x)
        else:
            total += x
    return total



if __name__ == "__main__":
    n = 50

    print("Фибоначчи — 50 число")
    r1 = measure(fib_iter, n)
    r2 = measure(fib_rec, n)

    print("\nСовпадают ли результаты?", r1 == r2)

    print("\nСумма вложенного списка")
    data = [1, [2, 3], [4, [5, 6]], [-1, -5], 0]
    s = sum_nested(data)
    print("Список:", data)
    print("Сумма:", s)



