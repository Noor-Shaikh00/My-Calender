import calendar
from random import choice

def show_calender():
    try:
        year = int(input("Enter The Year:"))
        month = int(input("Enter The Month:"))
        print("\n Calender")
        print(calendar.month(year,month))
    except ValueError:
        print("Please Enter Valid Numbers")

def main():
        while True:
            print("\n ... Calender App ...")
            print("1, Show Calender")
            print("2: Exit!")
            choice = input("Choose Options:")

            if choice == '1':
                show_calender()
            elif choice == '2':
                print("Exiting... Goodbye!")
                print("Developed By Noor Shaikh")
                break
            else:
                print("Invalid Choice. Please Try Again.")
                print("Developed By Noor Shaikh")
main()