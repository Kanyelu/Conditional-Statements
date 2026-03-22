number = int(input("Enter the number to check:"))

if number > 50:
    print("Number is greater than 50!")
    if number % 2 == 0:
        print("It's even!")
    else:
        print("It's odd!")

else:
    print("Odd!")

print("Calculate your BMI!")
weight = int(input("Your weight?"))
height = int(input("Your height?"))
bmi = weight/(height/100)**2

if bmi <= 18.4:
    print("Your underweight😬")
elif bmi <= 24.9:
    print("Your healthy!🙂")
elif bmi <= 29.9:
    print("Your overweight😮")
elif bmi <= 34.9:
    print("Your severely overweight😱") 
else:      
    print("Your obese!!🤯")

import datetime
print(datetime.datetime.now())
import calendar
print(calendar.calendar(2026))