def AreaRectangle(No1 , No2):
    Area = 0
    Area = (No1 * No2)
    return Area


def main():
    Length = int(input("Enter the Width : "))
    Width = int(input("Enter the Width :"))

    Ans = AreaRectangle(Length , Width)
    print("Area of Rectangle is : " , Ans)


if __name__ == "__main__":
    main()