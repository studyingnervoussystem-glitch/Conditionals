'''
x = int(input("What's x?: "))

if x % 2 == 0:
    print("Even")
else:
    print("Odd") '''


''' can do:  def is_even():
                 if n % 2 == 0:
            return True
        else:
            return False
            or return (n % 2 == 0)'''

def main():
    x = int(input("What's x?: "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")

def is_even(n):
        return True if n % 2 == 0 else False

main()





