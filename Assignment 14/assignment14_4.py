Min = lambda No1 , No2 : No1 if No1 < No2 else No2

def main():
    Value1 = int(input("Enter First Number :"))
    Value2 = int(input("Enter Second Number :"))
                
    Ans = Min(Value1 , Value2)
    print("Minimum Number is : " , Ans)

if __name__ == "__main__":
    main()