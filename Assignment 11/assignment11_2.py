def Count(No) :

    Count = 0
    Digit = 0

    while(No != 0) :
        Digit = No % 10
        Count = Count + 1
        No = (No // 10)     # (// -> Divide integers)

    return Count

def main():
    Value = int(input("Enter The Number :"))

    Ans = Count(Value)
    print("Count of Digit is :" , Ans)




if "__main__" == __name__ :
    main()


