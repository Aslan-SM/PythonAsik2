a = int(input()) # task 1
b = int(input())
print(abs(a - b))

n = int(input())
for i in range(0, n + 1, 2): # task 2
    print(i, end=" ")

n = int(input())
for i in range(n, -1, -1): # task 3
    print(i, end=" ")

price = float(input()) # task 4
if price > 500:
    price *= 0.9
print(f"TOTAL: {int(price)} USD Thank you!")

num = input()
sum1 = int(num[0]) + int(num[1]) + int(num[2]) # task 5
sum2 = int(num[3]) + int(num[4]) + int(num[5])
if sum1 == sum2:
    print("Yes")
else:
    print("No")

D, t1, t2 = map(int, input().split()) # task 6
speed1 = 15 / t1
speed2 = (D - 15) / t2
if speed1 > speed2:
    print("Before")
else:
    print("After")

sum_ = 0 # task 7
count = 0
while True:
    num = int(input())
    if num == 0:
        break
    sum_ += num
    count += 1
print(sum_)
print(sum_ / count)

num = int(input()) # task 8
max_ = num
min_ = num
while num != 0:
    if num > max_:
        max_ = num
    if num < min_:
        min_ = num
    num = int(input())

print(max_)
print(min_)

sum_ = 0 # task 9
while True:
    num = int(input())
    if num == 0:
        break
    if num % 2 != 0:
        sum_ += num
print(sum_)

sum_ = 0 # task 10
count = 0
odd_sum = 0
num = int(input())
max_ = num
min_ = num
while num != 0:
    sum_ += num
    count += 1

    if num > max_:
        max_ = num
    if num < min_:
        min_ = num
    if num % 2 != 0:
        odd_sum += num

    num = int(input())

print("Sum:", sum_)
print("Average:", sum_ / count)
print("Min:", min_)
print("Max:", max_)
print("Odd Sum:", odd_sum)
















































































