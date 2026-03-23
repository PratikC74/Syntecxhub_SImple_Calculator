import math

def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):

    if b == 0:
        return "Error: Cannot divide by zero."
    return a/b

def squareroot(a):
    if a < 0 :
        return  "Error: Cannot calculate square root of a negative number."
    return math.sqrt(a)


def power(a,b):
    return a**b

def ceil_value(a):
    return math.ceil(a)

def floor_value(a):
    return math.floor(a)  



def calculator():

    while True:
        print("---Advanced Calculator---")
        print("1.Add (+)")
        print("2.Subtract (-)")
        print("3.Multiply(*)")
        print("4.Divide(/)")
        print("5.Square Root (√)")
        print("6.Power (^)")
        print("7.Ceiling")
        print("8.Floor")
        print("9.Clear")
        print("10.Exit")


        choice = input("Enter your choice (1-10): ")


        if choice == "10":
            print("Goodbye!")
            break

        elif choice == "9":
            print("Calculator cleared.")

        elif choice in ["1", "2", "3", "4", "6"]:

            try:
                a = float(input("Enter the first number: "))
                b = float(input("Enter the second number: "))

            except ValueError:
                print("Invalid input.")
                continue


            if choice == "1":
                print("Result:",add(a,b))

            elif choice == "2":
                print("Result:",subtract(a,b))

            elif choice == "3":
                print("Result:",multiply(a,b))

            elif choice == "4":
                print("Result:",divide(a,b))        

            elif choice == "6":
                print("Result:",power(a,b)) 


        elif choice in ["5", "7", "8"]:

            try:
                a = float(input("Enter the number: "))

            except ValueError:
                print("Invalid input.")
                continue


            if choice == "5":
                print("Result:",squareroot(a))

            elif choice == "7":  
                print("Result:",ceil_value(a))

            elif choice == "8":
                print("Result:",floor_value(a)) 

            else:
                print("Invalid choice.")

if __name__ == "__main__":
    calculator()


