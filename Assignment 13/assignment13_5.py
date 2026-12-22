def DisplayGrade(Grade):
    if((Grade <= 100) and (Grade >= 75)):
        print("Distinction")
    elif((Grade <= 74) and (Grade >= 60)):
        print("First Class")
    elif((Grade <= 59) and (Grade >= 50)):
        print("Second Class")
    elif((Grade <= 49) and (Grade >= 0)):
        print("Fail")
    else:
        print("Invalid Number")


def main():
    Value = int(input("Enter the Marks : "))
    DisplayGrade(Value)


if __name__ == "__main__":
    main()