from MarvellousTools import *

addition = lambda A,B : (A+B)

def main():
    Data = [1,2,3,4,5,6]
    print("Input Data : " , Data)

    FData = ReduceX(addition , Data)
    print("Addition is : " , FData)

if __name__ == "__main__":
    main()