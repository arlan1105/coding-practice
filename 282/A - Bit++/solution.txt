num = int(input())
operation = {
    '++X' : 1,
    'X++' : 1,
    '--X' : -1,
    'X--' : -1
}
lt = [input() for _ in range(num)]
print(sum(operation.get(v, v) for v in lt))