class DMath:
    @staticmethod
    def add(x, y):
        return x + y

class Math:
    def add(self, x, y):
        return x + y

print("===================================== Test case 1 ============================")
print("dmath funcion add : ",DMath.add(1,2))

try:
    print("math funcion add : ",Math.add(1,2))
except Exception as e:
    print(e)

print("===================================== Test case 2 ============================")

dm = DMath()
print("dmath funcion add : ",dm.add(1,2))

m = Math()
print("math funcion add : ",m.add(1,2))

print("===================================== Test case 3 ============================")

print("dmath funcion add : ",DMath().add(1,2))
print("math funcion add : ",Math().add(1,2))