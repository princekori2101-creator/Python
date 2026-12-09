# Write a program to calculate simple interest where principal amount, rate of interest will
# be entered through keyboard.
p = int(input("Enter the princepal amount:"))
r = int(input("Enter the rate of interest:"))
t = int(input("Enter the time in years:"))

si = (p * r * t) / 100
print("Simple interest is:",si)