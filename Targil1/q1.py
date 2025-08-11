
# The program gets a string from the user and prints all the letters between the lowest letter and the highest letter
# main function - starting point
def main():
    # Asks text from the user and puts it in variable string
    string = input("Enter the text: ")
    # counter for how many small letters is variable count, it starts with the value 0
    count = 0
    # This loop is runnig on every note in the string
    for ch in string:
        # Checks if the note is a small letter, and if it is, it adds 1 to count
        if(ord(ch)>=ord('a') and ord(ch)<=ord('z')):
            count += 1
   
    # Checks if theere are less than two small notes, and if so it shows an output about that
    if(count<2):
        print("There are not at least two letters in the text")
    # Since count has at least the value 2, it will show the letters between the lower letter and the higher letter 
    else:
        # The variable minch starts with the Ascii value of 'z' but in the end it will have the Ascii value of the lowest letter in string
        minch=ord('z')
        # The variable minch starts with the Ascii value of 'a' but in the end it will have the Ascii value of the highest letter in string
        maxch =ord('a')
        # This loop is running on every note in the string, and will put the lowest letter to minch and the highest to maxch
        for ch in string:
            # Checks if the note is a small letter
            if (ord(ch)>=ord('a') and ord(ch)<=ord('z')) :                
                # Checks if the letter has lower value than minch, and if it i, it will place that value in minch
                if ord(ch) <= minch:
                    minch = ord(ch)
                # Checks if the letter has higher value than maxch, and if it i, it will place that value in minch
                if ord(ch) >= maxch:
                    maxch = ord(ch)

        # Calculates how many letters there are between minch and maxch, which is placed in variable num_of_leter_bet
        num_of_leter_bet=maxch-minch
        # Prints the lowest letter in string and the highest letter in string
        print("All the chars between",chr(minch) ,"and", chr(maxch) ,"are:")
        # Runs the loop to print all the letters between lowest letter and the highest letter, including them
        for i in range(num_of_leter_bet+1):
            print(chr(minch+i),end="")
# Start the program
main()
