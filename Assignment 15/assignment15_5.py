def Minimum(Values):
    Min = Values[0]

    
    for i in Values:
        if(i < Min):
            Min = i

    return Min


def main():
    Data = [5,4,2,6,2]

    Result = Minimum(Data)
    print("Min is : " , Result)

if __name__ == "__main__":
    main()