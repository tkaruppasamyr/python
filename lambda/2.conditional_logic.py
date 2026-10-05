check = lambda checknumber: "Even" if checknumber % 2 == 0 else "odd"
print("check odd number : ",check(7))
print("check even number : ",check(20))

maximum = lambda a,b : a if a > b else b

print("find maximum number : ",maximum(10,20))