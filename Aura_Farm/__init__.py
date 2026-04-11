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

    total=[]
    for i in range(num):
        result = num/(i+2)
        if result.is_integer():
            total.append(result)
        else:
            total.append(result)

    divisors = sum(1 for item in total if item.is_integer())
    if divisors == 1:
        print(f"\nThe number {num} is prime!\nIt has 2 divisors.") 
    else:
        print(f"\nThe number {num} is not prime!\nIt has {divisors+1} divisors.")

def two():
    print("Wait, bro, stay calm, feature #1 is still under development.")