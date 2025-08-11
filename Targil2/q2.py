
def numberList(n):
    """
    The function gets an integer and builds a list of integers in that size.
    The size must be at least 2 and bigger and returns a list of integers

    Parameters
    ----------
    n : size of the list of numbers - an integer that must be at least 2 and bigger

    Returns
    -------
    number_list : a list of numbers - a list of integers

    """
    number_list = [] # An empty list that will evantually will become the returned number list 
    if n>=2: # Checks that the size is at least 2 and bigger
        print("Enter",n,"numbers")
        for i in range(n): # Runs the loop till n
            number_list.append(int(input())) # Adds a number as an input to number_list
    return number_list

def operatorsList(n):
    """
    The function gets an integer and builds a list of operators in that size-1.
    The size must be at least 1 and bigger and returns a list of operators

    Parameters
    ----------
    n : size of the list of numbers - an integer that must be at least 1 and bigger

    Returns
    -------
    operators_list : a list of operators - a list of notes that consist of '*','+','-'
    """
    operators_list = [] # An empty list that will evantually will become the returned operators list 
    if n>=1: # Checks that the size is at least 1 and bigger
        print("Enter",n-1,"operators")
        for i in range(n-1): # Runs the loop till n-1
            operators_list.append(input()) # Adds an operator as an input to number_list
    return operators_list
    
def evaluate(number_list,operator_list):
    """
    The function gets a number list that has at least 2 numbers and an operators
    list that has at least 1 operator, the assumption is that their difference
    in size is 1 and the number list has the bigger size. it calculates the
    value of the postfix notation of the two lists and returns it.

    Parameters
    ----------
    number_list : list of numbers - a list of integers
    operator_list : list of bumbers - a list of notes that consist of '*','+','-'

    Returns
    -------
    value : returns the calculation of the postfix notation - an integer

    """

    value = number_list[-1] # Variable value first gets the last element of the number_list, in the end it will be the value of the postfix notation
    operator_list_reversed=[] # New operator list which will have the same operators as operator_list in a reverse order
    for i in range(len(operator_list)-1,-1,-1): # Runs from the last index of operator_list to 0
        operator_list_reversed.append(operator_list[i]) # Adds the element to list operator_list_reversed
    for i in range(len(operator_list_reversed)-1,-1,-1):# Runs the loop from the last index of the operator_list_reversed till the first
        if operator_list_reversed[i] =="*": # If the value of the operator is '*' it multiplies between value and number_list[i] and puts it in value
           value *= number_list[i]
        elif operator_list_reversed[i] =="+": # If the value of the operator is '+' it adds between value and number_list[i] and puts it in value
           value += number_list[i]
        elif operator_list_reversed[i] =="-": # If the value of the operator is '-' it reduces value and value from number_list[i] and puts it in value
            value = number_list[i] - value      
    return value
    
def main():
    """
    The entry function
    it gets an input of how many numbers are in the expression and builds one list 
    of numbers in that size using function numberList and builds another list of
    operators in that size-1 using the function operatorsList. then it prints
    the postfix value using the function evaluate that the lists make

    """
    amount_numbers = int(input("Enter the amount of numbers in the expression: ")) # Gets the size of the lists as input is placed in variable amount_numbers
    number_list=numberList(amount_numbers) # Calls function numberList and places the list in variable number_list
    operators_list=operatorsList(amount_numbers) # Calls function operatorsList and places the list in variable operators_list
    print("The postfix expression:\t",end='')
    for i in range(len(number_list)): # Prints all the elements in number_list
        print(number_list[i],end=' ') 
    for i in range(len(operators_list)): # Prints all the elements in operators_list
        print(operators_list[i],end=' ')
    print("\tequals:",evaluate(number_list, operators_list)) # Prints the value of the postfix notation
#Starts the program
main()