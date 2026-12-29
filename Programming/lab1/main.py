s1 = 0.0
for n in range(1,7):
    for m in range(1,12):
        s1 += (11.5 ** (-0.5)) + 2.5 / ((m + n) * (m ** 2 + n))

s2 = 0.0
n = 1
while n <= 6:
    m =1
    while m <=11:
        s2 += (11.5 ** (-0.5)) + 2.5 / ((m + n) * (m ** 2 + n))
        m +=1
    n +=1

s3 = 0.0
n = 1
while n <= 6:
    for m in range(1,12):
        s3 += (11.5 ** (-0.5)) + 2.5 / ((m + n) * (m ** 2 + n))
    n += 1
print(s1)
print(s2)
print(s3)
