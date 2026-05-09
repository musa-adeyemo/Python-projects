# Simple Interest Calculator

principal = float(input("The principal: "))
rate = float(input("The rate: "))
time = int(input("The time: "))
si = round((principal *rate *time)/ 100, 2)
total = si + principal
print(f"The simple interest after this period is {si}")
print(f"The total amount is {total}")