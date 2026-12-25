def main():
    n = int(input("Enter the number: "))
    binary = ""

    while n > 0:
        r = n % 2
        binary = str(r) + binary
        n = n // 2

    print("Binary equivalent =", binary)

if __name__ == "__main__":
    main()