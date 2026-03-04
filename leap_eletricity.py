# year = int(input("enter a year:"))
# if (year%4==0 and year%100!=0) or (year%400==0):
#     print(f"{year} is leap year")
# else:
#     print(f"{year} is not leap year")

#generate electricity bill as per the units

# for first 100 units--->2rs/unit
# next 100 units--->3rs/unit
# above 200 units-->5rs unit

bill=float(input("enter bills consumed units:"))
total=0
if bill<=100:
    total=bill*2
elif bill<=200:
    total=100*2+((bill-100)*3)
else:
    total=100*2+100*3+((bill-100)*5)
print(f" total bill amount {total}")
    