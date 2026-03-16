# A programm that calculates a laptop installment plan

# Declare and initialize the variables
# Store the total price
totalPrice = int(1200000)

# Store the deposit
deposit = int(300000)

# Store the duration
months = int(6)

#calculate the remaining balance
remBalance = totalPrice-deposit
# Calculate the monthly installment 
monthInstall = remBalance/months

#Display
print(f"The total price is {totalPrice:,} rwf.")
print(f"The deposit paid is {deposit:,} rwf.")
print(f"The remaining balance is {remBalance:,} rwf.")
print(f"The monthly installments is {monthInstall:,} rwf per month.")