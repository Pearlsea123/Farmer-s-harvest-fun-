#A Python program that tracks a farmer's harvest across 5 fields. You will calculate the total and average yield, pack the harvest into 25 kg bags, find the leftover grain, compare this year's harvest with last year's, and update the total with a bonus crop and seed reserve.
#Values and total.
Field1= int(input("How many kgs of crops are in field 1:"))
Field2= int(input("How many kgs of crops are in field 2:"))
Field3= int(input("How many kgs of crops are in field 3:"))
Field4= int(input("How many kgs of crops are in field 4:"))
Field5= int(input("How many kgs of crops are in field 5:"))
total= Field1 + Field2 + Field3 + Field4 + Field5
print ("The the total crop is", total)

#calculate average of all 5 crops
average= total/5
print ("the average amount of crops is ", average, "kgs")

#packing harvest
Bag_kg= int(input("how many kgs can your bags hold:"))
complete_bags= total//Bag_kg
print ("We have ", Bag_kg, "Kg bags and we can pack our crops into ", complete_bags, "complete bags.")
leftover= total%Bag_kg
print ("We have", leftover, "kgs, that could not be packed in completly full bags!")

# Comparing harvests!
Last_years_harvest= int(input("How many kgs of crops had we harvested last year:" ))
print ("more than last year", total>Last_years_harvest)
print ("Same as last year", total==Last_years_harvest)
print ("Less than last year", total<Last_years_harvest)
print ("Comparison Done!")
