Max = lambda No1 , No2 : No1 if No1 > No2 else No2

def main():
    Value1 = int(input("Enter the Number :"))
    Value2 = int(input("Enter the Number :"))
    Ans = Max(Value1 , Value2)
    print("Max Number is : " ,Ans)

if __name__ == "__main__":
    main()