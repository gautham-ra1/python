from datetime import datetime

name = input("Enter your name : ")
year_of_birth = int(input("Enter year of birth : "))

curent_year = datetime.now().year 

age = curent_year - year_of_birth

if age >= 60:
    print("SENIOR_CITIZEN")
else:
    print("NOT_SENIOR_CITIZEN")