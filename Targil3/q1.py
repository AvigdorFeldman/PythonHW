def Big_Even_Small_Odd_Num(s):
    """
    The function gets a sentence, and returns a string of the sum of
    the biggest number possible from non odd digits and the smamallest
    number possible from odd digits, if there are no numbers in the 
    string it will return 0

    Parameters
    ----------
    s : A string

    Returns
    -------
    string : A string of the sum of the biggest number possible from
    non odd digits and the smamallest number possible from odd 
    digits, if there are no numbers in s then it will return 0

    """
    A,B = 0,0 # Sets variables A,B to 0. A will have the biggest number possible from non odd digits, and B will have the smamallest number possible from odd digits
    cnt=[0]*10 # A counter list to check how much each digit from 0 till 9 appears in s, sets the first values of the elements of cnt to 0
    for i in s: # Runs the loop for each character in s
        if i>='0' and i<='9': # Checks if the character is a digit from 0 to 9, if so it adds by 1 in cnt in the placement of the numeric value of i
            cnt[int(i)]+=1
    i=8 # Sets variable i to 8, the biggest non odd digit from 0 till 9
    while i>-1: # Runs the loop as long as i isn't a negative number
        if cnt[i]>0: # Checks if cnt in the placement of i is a positive number, and if so it doubles A with i and adds i, then decreases cnt[i] by 1 
            A = A*10+i
            cnt[i]-=1
        else: # Since, cnt[i] is 0 it reduces 2 from i, to get to the next non odd number
            i-=2
    j=1 # Sets variable j to 1, the smallest odd digit from 0 till 9
    while j<10: # Runs the loop as long as j isn't a two-digit number
        if cnt[j]>0: # Checks if cnt in the placement of j is a positive number, and if so it doubles B with j and adds j, then decreases cnt[j] by 1 
            B = B*10+j
            cnt[j]-=1
        else: # Since, cnt[j] is 0 it adds 2 to j, to get to the next odd number
            j+=2
    if A==0 and B==0: # Checks if A and B are 0, actually if there are no digits in s, and if so returns 0 as a string
        return "(B=0 ו A=0) "+str(0)
    return str(A+B) +" = "+str(B)+" + "+str(A) # Since A and B are different from 0 it returns their sum as a string
def main():
    """
    The entry function, gets a string by input and while the string isn't an 
    empty string prints the sum of the biggest number possible from non odd
    digits and the smamallest number possible from odd digits using the 
    Big_Even_Small_Odd_Num() function, then it asks again input for the string.

    """
    string = input("Enter a string: ") # Gets the string as an input
    while string!='': # Runs the loop as long as string isn't an empty string
        print(Big_Even_Small_Odd_Num(string)) # Prints the requsted sum by calling function Big_Even_Small_Odd_Num()
        string = input("Enter a string: ") # Gets the string as an input again
# Starts the program
main()