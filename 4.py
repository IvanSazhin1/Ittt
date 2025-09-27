t = (1, 2, 3)
try:
    t[1] = 100
except TypeError as e:
    print(e)

t2 = t + (4, 5)
print(t2)
print(t2.count(3))
print(t2.index(4))
print(t)