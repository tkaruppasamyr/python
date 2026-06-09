from copy import deepcopy

a: list[int]=[1,2,3]
b: list[int] = a

b.append(999)

print(f"a value print : {a=}")
print(f"b value print : {b=}")

c: list[int]=[1,2,3]
d: list[int] = c.copy()

d.append(999)
print(f"c value print : {c=}")
print(f"d value print : {d=}")

print("=============copy checking ===========")

e : list[list[int]] = [[1,2],[3,4]]
f: list[list[int]] = e.copy()

f[0][0] = 999

print(f"e value print : {e=}")
print(f"f value print : {f=}")

g : list[list[int]] = [[1,2],[3,4]]
h: list[list[int]] = deepcopy(g)

h[0][0] = 999

print(f"e value print : {g=}")
print(f"f value print : {h=}")

