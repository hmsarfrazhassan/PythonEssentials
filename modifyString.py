def main():
    modify_str('test string')

def modify_str(string):
    for i in string:
        if i.isupper():
            i.lower()
        else:
            i.upper()
        print(i, end="") 

main()