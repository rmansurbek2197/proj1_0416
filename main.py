# 1
n = 10
s = 0
for i in range(1, n+1):
    s += i
print(s)

# 2
n = 7
f = 1
for i in range(1, n+1):
    f *= i
print(f)

# 3
n = 20
evens = []
for i in range(n):
    if i % 2 == 0:
        evens.append(i)
print(evens)

# 4
nums = [3, 7, 2, 9, 1, 5]
mx = nums[0]
mn = nums[0]
for x in nums:
    if x > mx:
        mx = x
    if x < mn:
        mn = x
print(mx, mn)

# 5
text = "hello world"
cnt = 0
for c in text:
    if c in "aeiou":
        cnt += 1
print(cnt)

# 6
arr = [1, 2, 3, 4, 5]
rev = []
for i in range(len(arr)-1, -1, -1):
    rev.append(arr[i])
print(rev)

# 7
n = 15
primes = []
for num in range(2, n+1):
    is_prime = True
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(num)
print(primes)

# 8
a, b = 0, 1
fib = []
for _ in range(10):
    fib.append(a)
    a, b = b, a+b
print(fib)

# 9
nums = [1, 2, 2, 3, 4, 4, 5]
unique = []
for x in nums:
    if x not in unique:
        unique.append(x)
print(unique)

# 10
n = 5
for i in range(1, n+1):
    row = ""
    for j in range(i):
        row += "*"
    print(row)
