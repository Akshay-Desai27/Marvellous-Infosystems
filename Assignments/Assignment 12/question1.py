#input the char and check weather it is vowel or not

def main():
    char = input("Enter the char:")

    if char=="a" or char=="e" or char=="i" or char=="o" or char=="u" or char=="A" or char=="E" or char=="I" or char=="O" or char=="U":
        print("Char is vowel")
    else:
        print("Char is not vowel")

if __name__ == "__main__":
    main()