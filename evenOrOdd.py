def main():
    num = int(input("Enter a number: "))
    peroty(num)

def peroty(num):

    if num % 2 == 0:
        print("Number is Even")
    else:
        print("Number is Odd")


main()