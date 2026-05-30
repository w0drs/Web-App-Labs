n = int(input())
arr = list(map(int, input().split()))

unique_scores = sorted(set(arr), reverse=True)

if len(unique_scores) > 1:
    print(unique_scores[1])
else:
    print(unique_scores[0])
    