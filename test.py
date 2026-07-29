def main():
    while True:
        n = int(input("Enter a positive number? ").strip())
        if n > 0: 
            test_function(n)
            break
        else: 
            continue
    
    
def test_function(val):
        if val % 2 == 0 and val >= 2 and val <= 5:
            print(f"Not Weird")
        elif val % 2 != 0 and val >= 6 and val <= 20:
            print(f"Weird")
        elif val % 2 == 0 and val > 20:
            print(f"Not Weird")
        else:
             print("Weird")
             

main()