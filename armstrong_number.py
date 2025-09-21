num = int(input("enter the number"))
sum = 0
temp = num
while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp //= 10
if num == sum:
    print("youre number is a armstrong number")
else:
    print("youre number is not a armstrong number")