OddEven = lambda No1 : True if (No1 % 2 != 0) else False

def main():
    Value = int(input("Enter the Number :"))
    Ans = OddEven(Value)
    print(Ans)



if __name__ == "__main__":
    main()