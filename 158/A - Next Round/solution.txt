n, k = map(int, input().split())
scores = list(map(int, input().split()[:n]))
print(sum(1 for s in scores if s >= scores[k-1] and s > 0))