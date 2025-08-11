from random import randrange # Imports a library so that it would be possible to genrate random integers
def hasPath(mat,Row,Col):
    """
    The function gets an integer matrix that has only 0-1 as in it's values and
    it's first index of the columns, a specific Row index of the matrix will be 
    from has1Path. Returns True if there is a path of 1's, or returns False if
    such path doesn't exist (this function will be used by has1Path to determine
    if The whole matrix has a path)

    Parameters
    ----------
    mat : a matrix of integers that has the values 0-1
    Row : will be added each time from has1Path, starts as 0 - an integer
    Col : the index 0 - an integer

    Returns
    -------
    bool : Returns True if there is a path of 1's, or returns False if such path
    doesn't exist

    """
    if Row == len(mat) or Row<0:
        return False
    if Col == len(mat[Row]):
        return hasPath(mat,Row+1,0)
    if mat[Row][Col] == 1 and Col == len(mat[Row]) - 1:
        return True
    if mat[Row][Col] == 1:
        return hasPath(mat,Row+1,Col+1) or hasPath(mat,Row-1,Col + 1) or hasPath(mat,Row,Col + 1)
    return False
def has1Path(mat,Row,Col):
    """
    The function get an integer matrix that has only 0-1 as in it's values and
    it's first index of the rows and columns. it uses function hasPath to determine
    if the matrix has path of 1's, and if so returns True, returns False for anything else

    Parameters
    ----------
    mat : a matrix of integers that has the values 0-1
    Row : the index 0 - an integer
    Col : the index 0 - an integer

    Returns
    -------
    bool : Returns True if there is a path of 1's, or returns False if a path 
    doesn't exist

    """
    if Row == len(mat):
       return False
    return hasPath(mat, Row, Col) or has1Path(mat,Row+1,Col)
    
def getList(cols):
    """
    The function gets a number and builds a list recursively that puts random
    integers from 0-1 using function randrange, it returns the list that was built
    (later will be used to build a row in the matrix in function getMatrix)

    Parameters
    ----------
    cols : an integer - the number of columns in the matrix

    Returns
    -------
    lst : a list of integers from 0-1

    """
    lst=[]
    if cols==0:         
        return lst
    x=randrange(0,2)
    lst.extend([x])
    lst.extend(getList(cols-1))    
    return lst
def getMatrix(rows,cols):
    """
    The function gets the rows and columns in the requested matrix and builds it
    using function getList, which builds each row and returns a matrix of integers
    that has values the 0-1 was built

    Parameters
    ----------
    rows : number of rows in the requested matrix - an integer
    cols : number of columns in the requested matrix - an integer

    Returns
    -------
    mat : a matrix of integers that has the values 0-1

    """
    mat=[]
    if rows==0:       
        return mat
    mat.append(getList(cols))
    mat.extend(getMatrix(rows-1,cols))
    return mat

def printList(lst):
    """
    The function gets a list of integers and prints that list recursively (later
    will be used in function printMatrix, since this function is used to print a 
    row)

    Parameters
    ----------
    lst : list of integers - list of 1's and 0's

    """
    if len(lst)==0:
        return
    printList(lst[:-1])
    print("%3d"%lst[-1], end=' ')
    
def printMatrix(mat):
    """
    The function gets a matrix of integers and calls function printList to print
    each row of the matrix

    Parameters
    ----------
    mat : matrix of integers - matrix of of 1's and 0's

    """
    if len(mat)==0:
        return
    printMatrix(mat[:-1])
    printList(mat[-1])
    print()
    
def main():
    """
    The entry function. Defines a requsted matrix, gets the number of rows and
    columns of a random matrix and creates it using function getMatrix. Using 
    function has1sPath it checks if there is a path of 1's from the first column
    till the last column. It prints the each matrixe using function printMatrix
    and prints True if there is a path of 1's, or False if there isn't a path 
    like that.

    """
    given6x6=[[0,1,1,1,0,1],[0,1,0,1,1,0],[1,0,0,0,0,0],[0,1,1,1,0,1],[1,0,0,0,0,0],[0,0,0,1,0,0]]
    rows= int(input("Please enter number of rows: "))
    cols = int(input("\nPlease enter number of columns: "))
    x=getMatrix(rows, cols)
    print("Random {}x{} matrix:".format(rows,cols))
    printMatrix(x)
    print(has1Path(x,0,0))
    print("\nGiven 6x6 matrix:")
    printMatrix(given6x6)
    print(has1Path(given6x6,0,0))
# Starts the program
main()
