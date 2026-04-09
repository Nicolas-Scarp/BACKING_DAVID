def one():
    while True:
        num=input("Enter a number: ")
        try:
            num=int(num)
            if num > 0:
                break
            else:
                print("Enter a positive number!")
                continue
        except:
            if num == "exit":
                exit()
            else:
                print("Do not type Strings or Floats!")
                continue

def two():
    print("Wait, bro, stay calm, feature #1 is still under development.")