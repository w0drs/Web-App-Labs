s1 = input()
s2 = input()

if len(s1) == 0 and len(s2) == 0:
    print("YES")
elif sorted(s1) == sorted(s2):
    print("YES")
else:
    print("NO")