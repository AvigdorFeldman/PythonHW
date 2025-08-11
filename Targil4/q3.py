
def isAlternatelySorted(l1):
    """
    The function gets a list of integers and returns True if the list is alternately 
    sorted, False otherwise. Alternately sorted list is a list that the elements
    in the even placement are gradually acending and elements in the odd placement
    are gradually decending.

    Parameters
    ----------
    l1 : a list of integers
    Returns
    -------
    bool : returns True if the list is alternately sorted, False otherwise
    """
    if  len(l1)<4:
        return True
    elif len(l1)==4:
        return l1[0]<l1[2] and l1[1]>l1[3]
    elif len(l1)==5:
        return l1[0]<l1[2] and l1[2]<l1[4] and l1[1]>l1[3]
    return l1[0]<l1[2] and l1[1]>l1[3] and isAlternatelySorted(l1[2:])

def countAlternatelySorted(the_big_L):
    """
    The function gets a list of lists, and counts how many of the lists are 
    alternately sorted using function isAlternatelySorted. It returns that count

    Parameters
    ----------
    the_big_L : list of lists - each list is an integer list

    Returns
    -------
    int : returns how many lists in the_big_L are alternately sorted

    """
    if the_big_L==[]:
        return 0
    return int(isAlternatelySorted(the_big_L[0]))+ countAlternatelySorted(the_big_L[1:])
            
def main():
    """
    The entry function. Defines 4 lists and checks if each list is alternately 
    sorted using funcrion isAlternatelySorted, and prints if it is. It also counts
    how many of the lists are sorted using function countAlternatelySorted and 
    prints that number

    """
    l1= [-15, -8, -5, -10, 1] 
    l2= [1, -2, 3, -4, 5, -6, 7, -18, 10, -19]
    l3=[1, -2, 3, -4, 3, -6, 7, -8, 10]
    l4=[1, -2, 3, 4, 5, -6, 7, -8, 10]
    the_big_L=[l1,l2,l3,l4]
    for l in the_big_L:
        print("The list",l,end=' is ')
        if(not(isAlternatelySorted(l))):
            print("not",end=' ')
        print("alternately sorted")
    print("The amount of alternately sorted lists is:",countAlternatelySorted(the_big_L))
# Starts the program
main()

