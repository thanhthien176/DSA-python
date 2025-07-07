from math import sqrt
import time

from decimal import Decimal, getcontext

def fibonacci_binet(n):
    getcontext().prec = n + 10  # Độ chính xác đủ lớn
    sqrt_5 = Decimal(5).sqrt()
    phi = (Decimal(1) + sqrt_5) / 2
    fib_n = (phi ** n / sqrt_5).to_integral_value(rounding="ROUND_HALF_UP")
    return int(fib_n)

def fib_approx(n):
    phi = (1 + sqrt(5)) / 2
    return int(round((phi**n) / sqrt(5)))

def factorial(n):
    print(n)
    if n == 1:
        return n
    return n* factorial(n-1)

# print(factorial(5))  # Output: 120
count = 0
def r_fibonacci(n):
    global count
    count+=1
    if n<=1:
        return n
    return r_fibonacci(n-1) + r_fibonacci(n-2)

def fibonacci(n):
    global count
    count+= 1
    if n <= 1:
        return n
    a,b = 0,1
    for _ in range(2, n+1):
        a,b = b, a+b
    return b
def fibonacci_tail(n, a=0, b=1):
    global count
    count +=1
    if n == 0:
        return a
    if n == 1:
        return b
    return fibonacci_tail(n-1, b, a+b)
    


# print(f'{1000}: fibonacci {fibonacci(1000)} - fib approx {fibonacci_binet(1000)}')
starttime01 = time.time() 
fibonacci_binet(100000)
endtime01 = time.time()
starttime02 = time.time() 
fibonacci(100000)
endtime02 = time.time()
print(f'fibonacci binet: {endtime01 - starttime01}')
print(f'fibonacci: {endtime02 - starttime02}')
