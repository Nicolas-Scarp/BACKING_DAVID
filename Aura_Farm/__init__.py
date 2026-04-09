def one():
    while True:
        num=input("Enter a number: ")
        try:
            num=int(num)
            if num > 1:
                break
            elif num < 1:
                print("Enter a positive number!")
                continue
            elif num == 1:
                print(f"\nThe number {num} is not prime!\nIt has only one divisor.")
                exit()
        except ValueError:
            if num == "exit":
                exit()
            elif not num:
                print("Cannot be empty!")
            elif num.isspace():
                print("It cannot contain only spaces.")
            else:
                print("Do not type Strings or Floats!")
                continue

            
            
    

def two():
    print("Wait, bro, stay calm, feature #1 is still under development.")