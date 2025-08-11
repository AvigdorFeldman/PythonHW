
""" The program gets 3 non negative numbers and sorts them firstly by their units, from left to right in a increasing sequence in units. 
If the units digit is the same for another number then it will print the two numbers in a decending sequence"""
# main function - starting point
def main():
    # Asks from the user 3 non negative numbers and puts them in variables a,b,c
    a=int(input("enter a non negative number:"))
    b=int(input("enter a non negative number:"))
    c=int(input("enter a non negative number:"))
    # Gets the digit of the units of each number
    a1=a%10
    b1=b%10
    c1=c%10
    # First we will check the first possibity, that the digits of the units of the numbers are different numbers
    # Checks if a1 is smaller then b1 and c1
    if a1<b1 and a1<c1:
        # Checks if b1 is smaller than c1, and if it is, it prints first a then b and finally c
        if b1<c1:
            print(a,b,c)
        # It means that c1 is smaller than b1, and it prints first a then c and finally b
        else:
            print(a,c,b) 
    # Cheks if b1 is smaller than a1 and c1
    elif b1<a1 and b1<c1:
        # Checks if a1 is smaller than c1, and if it is, it prints first b then c and finally a
        if a1<c1:
            print(b,a,c)
        # It means that c1 is smaller than a1, and it prints first b then c and finally a
        else:
            print(b,c,a)
    # Cheks if c1 is smaller than a1 and b1            
    elif c1<a1 and c1<b1:
        # Checks if a1 is smaller than b1, and if it is, it prints first c then a and finally b
        if a1<b1:
            print(c,a,b)
        # It means that b1 is smaller than a1, and it prints first c then b and finally a
        else:
            print(c,b,a)
    # Now it will check the second possibility, that 2 or all of the units digit have the same units digit
    else:
        # Checks if a1 and b1 are the same and bigger than c1 
        if a1==b1>c1:
            # Checks if a is bigger than b, or equal to it. and if so, it prints first c then a and finally b 
            if a>=b:
                print(c,a,b)
            # It means that b is bigger than a, and it prints first c then b and finally a
            else:
                print(c,b,a)
        # Checks if a1 and b1 are the same and smaller than c1
        elif a1==b1<c1:
            # Checks if a is bigger than b, or equal to it. and if so, it prints first a then b and finally c
            if a>=b:
                print(a,b,c)
            # It means that b is bigger than a, and it prints first b then a and finally c
            else:
                print(b,a,c)
        # Checks if c1 and b1 are the same and smaller than a1
        if a1>b1==c1:
            # Checks if b is bigger than c, or equal to it. and if so, it prints first b then c and finally a
            if b>=c:
                print(b,c,a)
            # It means that c is bigger than b, and it prints first c then b and finally a
            else:
                print(c,b,a)
        # Checks if c1 and b1 are the same and bigger than a1
        elif a1<b1==c1:
            # Checks if c is bigger than b, or equal to it. and if so, it prints first a then c and finally b
            if c>=b:
                print(a,c,b)
            # It means that b is bigger than c, and it prints first a then b and finally c
            else:
                print(a,b,c)
        # Checks if c1 and a1 are the same and smaller than b1
        if b1>a1==c1:
            # Checks if a is bigger than c, or equal to it. and if so, it prints first a then c and finally b
            if a>=c:
                print(a,c,b)
            # It means that c is bigger than a, and it prints first c then a and finally b
            else:
                print(c,a,b)
        # Checks if c1 and a1 are the same and bigger than b1
        elif b1<a1==c1:
            # Checks if c is bigger than a, or equal to it. and if so, it prints first b then c and finally a
            if c>=a:
                print(b,c,a)
            # It means that a is bigger than c, and it prints first b then a and finally c
            else:
                print(b,a,c)
        # Checks if a1,b1,c1 are the same digit, then it will print first the biggest of the 3 then the middle one and finally the smallest one
        if a1==b1==c1:
            # Checks if a is bigger than b ,or equal to it and if b is bigger than c, or equal to it then prints that order           
            if a>=b>=c:
                print(a,b,c)
            # Checks if a is bigger than c, or equal to it and if c is bigger than b , or equal to it then prints that order
            elif a>=c>=b:
                print(a,c,b)
            # Checks if b is bigger than a, or equal to it and if a is bigger than c, or equal to it then prints that order
            elif b>=a>=c:
                print(b,a,c)
            # Checks if b is bigger than c, or equal to it and if c is bigger than a, or equal to it then prints that order
            elif b>=c>=a:
                print(b,c,a)
            # Checks if c is bigger than b, or equal to it and if b is bigger than a, or equal to it then prints that order
            elif c>=b>=a:
                print(c,b,a)
            # Checks if c is bigger than a, or equal to it and if a is bigger than b, or equal to it then prints that order
            elif c>=a>=b:
                print(c,a,b)
# Starts the program   
main()
