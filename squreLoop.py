def main():
    while True:
        n = int(input())
        if n > 0:
            squrEachNum(n)
            break
        else:
            continue

def squrEachNum(n):
    for i in range(n):
        print(i * i)

main()