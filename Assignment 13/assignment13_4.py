def DisplayBinary(No):
    Rem = 0
    Digit = ""

    while(No != 0):
        Rem = No % 2
        Digit =str(Rem) + Digit 
        No = (No // 2)

    print(Digit)


def main():
    Value = int(input("Enter the Number :"))
    DisplayBinary(Value)


if __name__ == "__main__":
    main()