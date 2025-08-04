def main():
    numero = int (input ("Digit um número: "))


    i = 2

    while numero != i:
        if numero % i == 0:
            break
        i += 1

    if numero == i:
        print("O número", numero, "é primo")
    elif numero == 1:
        print("O número 1 não é primo")
    else:
        print("O numero", numero, "não primo porque é divisilvel por", i)

        return
    main()