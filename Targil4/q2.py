

def areAlmostEqual(s1,s2):
    """
    The function gets 2 strings and returns True if they are considered almost 
    equal, and False if they are not. Strings are considered almost equal if 
    they are the same if we reduce repeating characters in a row

    Parameters
    ----------
    s1 : a string
    s2 : a string

    Returns
    -------
    bool : returns True if s1 and s2 are considered almost equal, and False if 
    they are not

    """
    if s1=="":
        return False
    if s2=="":
        return True
    if s2[-1]==s1[-1]:
        return areAlmostEqual(s1, s2[:-1])
    return areAlmostEqual(s1[:-1], s2)
def main():
    """
    The entry function. Defines 8 string and checks each pair if that pair is almost
    equal using function areAlmostEqual, then it prints if each pair is almost 
    equal

    """
    str1="happy spring"
    str2="happpy   spriingggg"
    if areAlmostEqual(str1,str2):
        print('"'+str1+'"'+" and "+'"'+str2+'"'+" are almost equal")
    else:
        print('"'+str1+'"'+" and "+'"'+str2+'"'+" are not almost equal")

        
    str3="Happy Spring"
    str4="Hapsy ring"
    if areAlmostEqual(str3,str4):
        print('"'+str3+'"'+" and "+'"'+str4+'"'+" are almost equal")
    else:
        print('"'+str3+'"'+" and "+'"'+str4+'"'+" are not almost equal")

    str5="HHHapy     Summer "
    str6="Happy Sumerrrr "
    if areAlmostEqual(str5,str6):
        print('"'+str5+'"'+" and "+'"'+str6+'"'+" are almost equal")
    else:
        print('"'+str5+'"'+" and "+'"'+str6+'"'+" are not almost equal")
    str7="HHHapy     Summer"
    str8="Happy Sumerrrr "
    if areAlmostEqual(str7,str8):
        print('"'+str7+'"'+" and "+'"'+str8+'"'+" are almost equal")
    else:
        print('"'+str7+'"'+" and "+'"'+str8+'"'+" are not almost equal")
       
# Starts the program
main()