# n % 10 - способ найти последнее число
size_numbers = int(input())
numbers_mass = []
answer = 0

for i in range(size_numbers):
    numbers_mass.append(int(input()))

for i in numbers_mass:
    if i % 4 == 0 and i % 10 != 8:
        answer += 1
print(answer)