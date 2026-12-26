from MarvellousTools import *

Square = lambda No : (No*No)

def main():
    Data = [1,2,3,4,5,6,7]
    print("Input Data : " , Data)

    MData = list(MapX(Square , Data))
    print("Data after Map is : " , MData)


if __name__ == "__main__":
    main()

