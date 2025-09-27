from copy import deepcopy
from operator import index
import copy
a = [7, 2, 5]
a.append(4)
a.insert(1, 10)
b = [1, 1, 1]
a.extend(b)
a.remove(7)
a.pop(6)
a.sort()
a.reverse()
d = a.count(2)
g = index(1)
copy1 = a.copy()
copy2 = copy.deepcopy(a)
a.clear()
print(copy1, copy2)
