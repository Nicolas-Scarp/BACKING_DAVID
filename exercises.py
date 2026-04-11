import Aura_Farm

function = {
    "1":Aura_Farm.one,
    "2":Aura_Farm.two
}

func=input("Which function do you want to run?? ")

choice=function.get(func)

if choice:
    choice()
else:
    print("Function Not Found")