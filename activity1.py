#Take a number from the user
n = int(input("Enter the number whose sum you want to find: "))

#store total sum
sum = 0

#Loop from 1 to n 
for i in range(1, n+1):
    sum = sum + i
    print("\n Sum =", sum)