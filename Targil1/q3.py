
# The program gets a hexadecimal number as a string and prints the decimal value, before that it will filter strings that arent hexadecimal or consist of capital and small letters
# main() function - starting point
def main():
    # Gets a string as an input and puts it in variable hexa
    hexa = input("Enter a hexadecimal number:\n")
    # A boolean variable that starts with the value True, will be used to keep the filtering loop to continue running
    flag = True
    # A variable that counts how many notes there are in hexa, starts with the value 0
    count=0
    # Runs the loop on every note in hexa to make count, count how many notes are in hexa
    for ch in hexa:
        count += 1
    # Variable countA, starts with the value 0, will consist with how many notes are numerical and how many notes are from A to F from hexa
    countA=0
    # Variable counta, starts with the value 0, will consist with how many notes are numerical and how many notes are from a to f from hexa
    counta=0
    # Runs the loop as long as flag remains True, until the hexa is inputed correctly
    while(flag):
        # Runs the loop for all the notes in hexa
        for ch in hexa:
            # Checks if ch is numerical, and if so it will add 1 to countA and counta
            if(ord(ch)>=ord('0') and ord(ch)<=ord('9')):
                countA += 1
                counta += 1
            # Checks if ch is a letter from A to F or a to f
            elif((ord(ch)>=ord('A') and ord(ch)<=ord('F')) or (ord(ch)>=ord('a') and ord(ch)<=ord('f'))):
                # If the letter is from A to F then it will add 1 to countA
                if(ord(ch)>=ord('A') and ord(ch)<=ord('F')):
                    countA += 1
                # If the letter is from a to f then it will add 1 to counta
                else:
                    counta += 1
        # Checks if either hexa consist of letters from A to Z or a to z, and if so then the hexa was inputed correctly. It makes flag False to stop the while loop and continue to calculate hexa's decimal value 
        if(count==countA or count==counta):
            flag = False
        # Since the former condition was false, hexa was inputed incorrectly. It will ask for a different input and will return the process until it is correct
        else:
            # Gets a new string as an input and puts it in variable hexa 
            hexa = input("Enter a hexadecimal number again:\n")
            # the variable count returns to the value 0
            count=0
            # Runs the loop on every note in hexa to make count, count how many notes are in hexa
            for ch in hexa:
                count += 1
            # the variables countA and counta return to the value 0
            countA=0
            counta=0
    # The decimal value of hexa, starts with 0
    dec = 0
    # Runs the loop for every note in hexa, to calculate dec
    for ch in hexa:
        # Checks if ch is numerical and then calculates its hexadecimal value by ch's placement in hexa, and adds that to dec.
        if(ord(ch)>=ord('0') and ord(ch)<=ord('9')):
            # calculates dec by making ch an integer and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
            dec += int(ch) * 16 ** (count-1)
            # Decreases count for the next ch
            count -= 1
        # Checks if ch is a letter from A to F and then calculates its hexadecimal value by ch's placement in hexa, and adds that to dec.
        elif(ord(ch)>=ord('A') and ord(ch)<=ord('F')):
            # Checks if the value of ch is A, and if so it will calculate dec
            if(ch=='A'):
                # Calculates dec by switching A with 10 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 10 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1
            # Checks if the value of ch is B, and if so it will calculate dec
            elif(ch=='B'):
                # Calculates dec by switching B with 11 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 11 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1
            # Checks if the value of ch is C, and if so it will calculate dec
            elif(ch=='C'):
                # Calculates dec by switching C with 12 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 12 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1
            # Checks if the value of ch is D, and if so it will calculate dec
            elif(ch=='D'):
                # Calculates dec by switching D with 13 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 13 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1
            # Checks if the value of ch is E, and if so it will calculate dec
            elif(ch=='E'):
                # Calculates dec by switching E with 14 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 14 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1 
            # Since former conditions were False, the value of ch is F, and if so it will calculate dec
            else:
                # Calculates dec by switching F with 15 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 15 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1
        else:
            # Checks if the value of ch is a, and if so it will calculate dec
            if(ch=='a'):
                # Calculates dec by switching a with 10 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 10 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1
            # Checks if the value of ch is b, and if so it will calculate dec
            elif(ch=='b'):
                # Calculates dec by switching b with 10 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 11 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1
            # Checks if the value of ch is c, and if so it will calculate dec
            elif(ch=='c'):
                # Calculates dec by switching c with 10 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 12 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1
            # Checks if the value of ch is d, and if so it will calculate dec
            elif(ch=='d'):
                # Calculates dec by switching d with 10 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 13 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1
            # Checks if the value of ch is e, and if so it will calculate dec
            elif(ch=='e'):
                # Calculates dec by switching e with 10 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 14 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1   
            # Since former conditions were False, the value of ch is f, and if so it will calculate dec
            else:
                # Calculates dec by switching f with 10 and multiply it with it's weight (weight equals 16^(count-1), count-1 is the placement)
                dec += 15 * 16 ** (count-1)
                # Decreases count for the next ch
                count -= 1
    # Prints dec
    print(hexa,"converted to decimal is:",dec)
# Starts the program               
main()