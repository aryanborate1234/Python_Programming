def Addition(value1 , value2):
    Result = 0
    Result = (value1 + value2)
    return Result


def Substraction(value1 , value2):
    Result = 0
    Result = (value1 - value2)
    return Result

def Multiplication(value1 , value2):
    Result = 0
    Result = (value1 * value2)
    return Result


def Division(value1 , value2):
    Result = 0
    Result = (value1 / value2)
    return Result


def Main():
    No1 = int(input("Enter First Number : "))
    No2 = int(input("Enter Second Number : "))

    Add = Addition(No1 , No2)
    print("Addition is : " , Add)

    Sub = Substraction(No1 , No2)
    print("Difference is : " , Sub)

    Mult = Multiplication(No1 , No2)
    print("Multiplication is : " , Mult)

    Div = Division(No1 , No2)
    print("Division is : " , Div)
    


if __name__ == "__main__":
    Main()