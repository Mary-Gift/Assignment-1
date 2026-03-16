# A programm that calculates a  generator fuel consumption

#Decalre and initialize the variables
# Store the liter per hour
literPerHour = float(2.5)
# Store the amount per liter
amountPerLiter = int(1800)
# Store the duration the generator runs (Hours)
duration = int(5)

# Calculate the total fuel consumed
totalFuelCon = literPerHour*duration
# Calculate the total fuel cost
totalFuelCost =  totalFuelCon*amountPerLiter

# Display
print("The generator consumes",literPerHour,"liters per hour.")
print("The total fuel consumed by the generator in",duration,"hours is",totalFuelCon,"liters.")
print(f"The total cost to run the generator for {duration:,} hours is {totalFuelCost:,} rwf.")