def Palindrome(No):
    Original = No  # xerox
    Digit = 0
    Reverse = 0

    while(No != 0):
        Digit = No % 10
        Reverse = (Reverse * 10 + Digit)
        No = (No // 10)

    if(Reverse == Original):
        return True
    else:
        return False

def main():
    Value = int(input("Enter the Number :"))
    Ans = Palindrome(Value)

    if(Ans == True):
        print("Palindrome")
    else:
        print("Not Palindrome")    

if __name__ == "__main__":
    main()        