Divisibly5 = lambda No : True if (No % 5 == 0) else False

def main():
    Value = int(input("Enter the Number : "))
    Ans = Divisibly5(Value)
    print(Ans)


if __name__ == "__main__":
    main()