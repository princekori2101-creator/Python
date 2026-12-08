''' Write a program to calculate the total and percentage of marks where marks of three subjects 
will be entered through the keyboard.'''

phy = int(input("Enter marks of Physics:"))
che = int(input("Enter marks of Chemistry:"))
maths = int(input("Enter marks of Maths:"))
total_marks = 300

Sum = phy + che + maths
print("Total marks is:", Sum)
obtained = Sum

percentage = (obtained/total_marks)*100
print("Percentage is:",percentage)