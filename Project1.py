# Bill Splitter
total_people = int(input("How many of you are splitting the bill?"))
total_amount = float(input("How much are you splitting?"))

print(f"Each of you are to pay {total_amount / total_people}$.")
print(f"You are adding a tip of 10%, so you are to pay " 
        f"{((10/100 * total_amount) + total_amount) / total_people}$.")