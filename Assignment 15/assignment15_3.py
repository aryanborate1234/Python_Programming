from MarvellousTools import *

CheckOdd = lambda No : (No % 2 != 0)

def main():
    Data = [1,2,3,4,5,6,7]
    print("Input Data : ",Data)

    FData = list(filterX(CheckOdd , Data))
    print("Data After Filter is : " , FData)


if __name__ == "__main__":
    main()