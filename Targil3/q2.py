def Backwards(s):
    """
    The function gets a sentance (string), of words from the abc and returns 
    the reversed order of words of the sentance with only one ' ' between words
    if s was ' ' or an empty string it returns an empty string

    Parameters
    ----------
    s : A sentance built from the abc letters and ' ' ore tabs - a string

    Returns
    -------
    new_s : The reversed order of words of the sentance with only one ' '
    between words or an empty string - a string

    """
    new_s ='' # The reversed sentance, starts as an empty string, is called new_s
    if(s!='' and s!=' '): # Checks that s has at least 1 word
        list_st=[] # Creates an empty list of words, later the words will be put there, the list is called list_st
        st = '' # # Create an empty string, will have a word before inserting it to list_st, is assigned as st
        count_chars=0 # Counter for the amount of characters of s
        for x in s: # Runs the loop for every character in s
            if x>='a' and x<='z': # Checks if x is a letter from the abc, and if so adds it to st
                st +=x 
            count_chars+=1 # Increase count_chars by 1
            if x == ' ' or x=='\t' or count_chars==len(s): # Checks if x is ' ' or a tab or it reached the last character in the sentance, and if so it inserts st to list_st and resets st as an empty string
                list_st.append(st)
                st = ''
        for i in range(len(list_st)-1,-1,-1): # Runs the loop from the last element in list_st till the last
            if(list_st[i]!=' ' and list_st[i]!='\t' and list_st[i]!=""): # Checks if the element is a list_st[i] is a word, and if so adds it to new_s with one ' '
                new_s += list_st[i] +' '
        if new_s[-1]==' ' or new_s[-1]=='\t': # Checks if the last character in new_s is ' ' or tab and if so performs slicing on new_s so it wont have a ' ' or tab as the last character
            new_s=new_s[:-1:]
        return new_s # return new_s
    return new_s # Since s only had ' ' or was an empty string it returns an empty string

def main():
    """
    The entry function, Runs the Backwords funcion, which is used to reverse 
    the order of words in a sentance (each word is seprated by one ' '), if the
    sentacne had only ' ' or was an empty string it will print an empty string 
    and prints that on four defined examples.

    """
    # Prints the 4 defined examples using function Backwards
    print(Backwards(" this is a   nice day "))
    print(Backwards("we are the   people   we have been   waiting for"))
    print(Backwards(""))
    print(Backwards(" "))
# Starts the program
main()
