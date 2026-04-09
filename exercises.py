import Aura_Farm

function = {
    "one":Aura_Farm.one,
    "two":Aura_Farm.two
}

func=input("Which function do you want to run?? ").lower()

choice=function.get(func)

if choice:
    choice()
else:
    print("Function Not Found")