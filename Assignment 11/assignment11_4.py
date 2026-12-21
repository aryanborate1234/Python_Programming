def DisplayReverse(No):
    Digit = 0
    while(No != 0):
        Digit = No % 10
        print(Digit , end="")
        No = (No // 10)


def main():
    Value = 0
    Value = int(input("Enter the Number : "))
    DisplayReverse(Value)

if __name__ == "__main__":
    main()