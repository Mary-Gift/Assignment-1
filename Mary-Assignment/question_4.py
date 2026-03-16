# A programm that calculates the printing services in a computer lab

# Declare and initialize the variables
# Store the total pages printed
totalPages = int(85)
# Store the cost per page
costPerPage = int(50)

# Calculate the total printing cost
totalPrintCost = totalPages*costPerPage

# Display
print("The total pages printed is ",totalPages,"pages.")
print("The cost per page is",costPerPage,"rwf.")
print(f"The total printing cost therefore is {totalPrintCost:,} rwf.")