n = int(input())
coordinates = [list(map(int, input().split()[:3])) for i in range(n)]
if all(sum(xyz) == 0 for xyz in zip(*coordinates)):
    print('YES')
else:
    print('NO')