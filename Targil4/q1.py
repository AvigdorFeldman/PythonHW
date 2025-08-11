
def existDif(lst,m,L,R):
    """
    The function gets a gradual ascending integer list a value of difference, 
    the first index and the last index of the list. Returns True if the value of
    difference equals to the difference of 2 adjacent elements in the list,
    otherwise it returns False

    Parameters
    ----------
    lst : a gradual ascending integer list
    m : value of difference - an integer
    L : first index of the list - an integer
    R : last index of the list - an integer

    Returns
    -------
    bool : Returns True if m equals to the difference of 2 adjacent elements in
    lst, otherwise it returns False

    """
    if len(lst) < 2:
        return False
    index_mid=(L+R)//2
    if R-L<1 or  (R-L==1 and lst[R]-lst[L]!=m):
        return False
    midL=lst[index_mid]-lst[index_mid-1]
    midR=midL+1
    if R-L==1 and lst[R]-lst[L]==m:
        return True
    if midL==m or midR==m:
        return True
    if midR<m:
        return existDif(lst, m, index_mid+1, R)
    return existDif(lst, m, L, index_mid-1)
  
def main():
    """
    The entty function. Defines 2 integer lists and values of difference (integer) and checks
    if each list has these values between 2 adjacent elements in the list using
    function existDif. Then it prints the appropriate output (the difference exists or not)

    """
    lst1=[3,6,10,15,21,28,36]
    lst2=[-5,-1]
    lst_difference_values=[10,4]
    lists=[lst1,lst2]
    for lst in lists:
        L=0
        R=len(lst)-1
        for m in lst_difference_values:
            print("The difference",m,end=' ')
            if not existDif(lst, m, L, R):
                print("doesn't exist",end=' ')
            else:
                print("exists",end=' ')
            print("in",lst)
# Starts the program
main()
    
    
   
    