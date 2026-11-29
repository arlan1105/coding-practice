num = int(input())
names = {}
results = []
 
for i in range(num):
    key = input()
    if key not in names:
        names[key] = 1
        results.append('OK')
    else:
        count = names[key]
        new_key = key + str(count)
        while new_key in names:
            count += 1
            new_key = key + str(count)
        names[key] = count + 1
        names[new_key] = 1
        results.append(new_key)
        
for r in results:
    print(r)