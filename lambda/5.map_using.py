numbers = [1, 2, 3, 4, 5]

print("======== Solution one =========")

result = []

for num in numbers:
    result.append(num * num)

print("solution one: ",result)

print("================ Solution two =========")

result_two = [num * num for num in numbers]

print("solution two: ",result_two)

print("======== Lambada solving issues =========")

result_lam = list(map(lambda x: x * x, numbers))

print(result_lam)