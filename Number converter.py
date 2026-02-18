def decimal_to_binary(number):
    return bin(number).replace("0b", "")

def binary_to_decimal(number):
    return int(number, 2)

def decimal_to_octal(number):
    return oct(number).replace("0", "")

def octal_to_decimal(number):
    return int(number, 8)

def decimal_to_hexadecimal(number):
    return hex(number).replace("0x", "")

def hexadecimal_to_decimal(number):
    return int(number, 8)

def main():
    while True:
        print("\nNumber Converter")
        print("1. Decimal to Binary")
        print("2. Binary to Decimal")
        print("3. Decimal to Octal")
        print("4. Octal to Decimal")
        print("5. Decimal to Hexadecimal")
        print("6. Hexadecimal to Decimal")
        print("7. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            number = int(input("Enter a decimal number: "))
            print(f"The decimal representation of {number} is: {decimal_to_binary(number)}")
        elif choice == "2":
            number = input("Enter a binary number: ")
            print(f"The binary representation of {number} is: {binary_to_decimal(number)}")
        elif choice == "3":
            number = int(input("Enter a decimal number: "))
            print(f"The octal representation of {number} is: {decimal_to_octal(number)}")
        elif choice == "4":
            number = input("Enter an octal number: ")
            print(f"The decimal representation of {number} is: {octal_to_decimal(number)}")
        elif choice == "5":
            number = int(input("Enter a decimal number: "))
            print(f"The hexadecimal representation of {number} is: {decimal_to_hexadecimal(number)}")
        elif choice == "6":
            number = input("Enter a hexadecimal number: ")
            print(f"The decimal representation of {number} is: {hexadecimal_to_decimal(number)}")
        elif choice == "7":
            print("GOODBYE!. We hope to see you again!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
