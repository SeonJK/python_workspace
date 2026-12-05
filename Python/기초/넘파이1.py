import numpy as np

a = [1,2,3,4,5]
b = np.array(a)

print(type(a))
print(type(b))
print()
print(b * 2 + 1)
# 넘파이 배열이 아니어서 a는 에러남
print(a * 2 + 1)