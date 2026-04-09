def um():
    while True:
        num=input("Digite um número: ")
        try:
            num=int(num)
            if num > 0:
                break
            else:
                print("Digite um número positivo!")
                continue
        except:
            if num == "exit":
                exit()
            else:
                print("Não Digite Strings nem Floats!")
                continue

