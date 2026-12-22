DisplayMax = lambda A,B,C : max(A,B,C)

def main():
    Value1 = int(input("Enter First Number :"))
    Value2 = int(input("Enter Second Number :"))
    Value3 = int(input("Enter Third Number :"))

    Ans = DisplayMax(Value1 , Value2 , Value3)
    print("Largest Number is : " , Ans)

if __name__ == "__main__":
    main()
