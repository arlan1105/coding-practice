num = int(input())
lt = []
for i in range(num):
    lt += [[int(n) for n in input().split(' ')]][:3]
print(sum(1 for l in lt if sum(l) >= 2))