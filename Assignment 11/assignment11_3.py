def DisplaySum(No):
    Sum = 0
    Digit = 0
    while(No != 0):
        Digit = No % 10
        Sum = Sum + Digit
        No = (No // 10)

    return Sum    


def main():
    Value = int(input("Enter the Number :"))
    Ans = DisplaySum(Value)
    print("Addition of Digits is :",Ans)


if __name__ == "__main__":
    main()    