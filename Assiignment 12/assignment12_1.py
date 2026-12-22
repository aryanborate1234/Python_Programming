def CheckVowel(ch):
    if (ch < 'a' or ch > 'z'):
        print("Invalid CHaracter")

    elif(ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u'):
        print("Vowel")
    else:
        print("Consonant")    


def main():
    ch = input("Enter the character : ")
    Ans = CheckVowel(ch)

if __name__ == "__main__":
    main()        