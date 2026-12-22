def AreaCircle(rValue):
    Area = 0
    Pi = 3.14

    Area = (Pi * rValue * rValue)
    return Area

def main():
    Radius = int(input("Enter the Radius : "))
    Ans = AreaCircle(Radius)
    print("Area of Circle is : " , Ans)


if __name__ == "__main__":
    main()