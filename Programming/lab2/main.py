a = [float(x) for x in input().split()]
b = [float(x) for x in input().split()]
p = 0.0
for i in range(len(a)):
    p += a[i] * b[i]
print(p)
