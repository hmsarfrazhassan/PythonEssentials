
#  while loop
# i = 3
# while i != 0:
#     print("meow")
#     i -= 1

# for loog
# from datetime import datetime

# now = datetime.now()

# print(now)
# for i in range(1000000):
#     print(i)

# now1 = datetime.now()
# print(now)
# print(now1)

def main():
    number = getNumber()
    meow(number)

def meow(n):
    for _ in range(n):
        print("meow")

def getNumber():
    while True:
        n = int(input("What's the number? "))
        if n > 0:
            return n

main()


