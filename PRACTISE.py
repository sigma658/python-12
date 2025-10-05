#1
import math
a = int(input("a:"))
b = int(input("b:"))
print(math.gcd(a,b))
#2
import math
a = int(input("a:"))
b = int(input("b:"))
print(math.lcm(a,b))
#3
def sigma(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print(sigma(59))  
#4
def hoàn_hảo(n):
    sigma = sum(i for i in range(1,n)if n % i == 0)
    return sigma == n
print(hoàn_hảo(90))
#5
import math
def sigma(n):
    return int(math.sqrt(n))**2 == n

print(sigma(20)) 
#6
import math
from functools import reduce

arr = list(map(int, input("arr:").split()))

ucln = reduce(math.gcd, arr)                  
bcnn = reduce(lambda a, b: a*b // math.gcd(a,b), arr)  

print("UCLN:", ucln)
print("BCNN:", bcnn)
#7
def perfect(n):
    tong = 0
    for i in range(1, n):
        if n % i == 0:
            tong += i
    return tong == n

for i in range(1, 1001):
    if perfect(i):
        print(i, end=" ")
#8
N = int(input("Nhập N: "))
count = 0
for i in range(1, N+1):
    if N % i == 0:
        count += 1
print( N, count)
#9
def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0: return False
    return True

a, b = map(int, input("Nhập a b: ").split())
count = 0
for i in range(a, b+1):
    if is_prime(i):
        count += 1
print("Số nguyên tố trong khoảng:", count)
#10
N = int(input("Nhập N: "))

uoc = 1
for i in range(2, N):
    if N % i == 0:
        uoc = i 
print(uoc)
#11
import math

def is_strong(n):
    s = sum(math.factorial(int(d)) for d in str(n))
    return s == n

N = int(input("Nhập N: "))
if is_strong(N):
    print(N, "là Strong number")
else:
    print(N, "ko phai Strong")