# A programm to calculate hostel room sharing

#Declare and inistiallize
# Store the room cost
roomCost = int(240000)
# Store the number of students
numStudents = int(3)

# Calculate how much each student should pay
perStudent = roomCost/numStudents

# Display
print(f"The total cost for the room per semester is {roomCost:,} rwf.")
print("If there are 3 students per room:")
print(f"The total cost per student is {perStudent:,} rwf in a semester.")