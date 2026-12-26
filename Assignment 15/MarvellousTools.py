def filterX(Task , Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        if(Ret == True):
            Result.append(no)

    return Result

def MapX(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)

    return Result  


def ReduceX(Task , Elements):
    Ret = 0

    for no in Elements:
        Ret = Task(Ret,no)

    return Ret
