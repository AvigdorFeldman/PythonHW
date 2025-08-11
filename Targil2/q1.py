days_in_month_list = [31,28,31,30,31,30,31,31,30,31,30,31] # Global list of the amount of days in every month
def legalYear(y):
    """
    The function gets a number of a year and checks if its a legal year, a year
    between 1900 to 2023 included is considered legal, it returns True for legal
    and False for illegal

    Parameters
    ----------
    y : A year - integer

    Returns
    -------
    bool: True if the year is between 1900 - 2023 included, False for anything else


    """
    if y>=1900 and y<=2023: # Checks the statements for a legal year
        return True
    return False

def leapYear(y):
    """
    The function gets a number of a year and checks if that year is a leap year. It returns
    True if the year is a leap year, and if its not it returns False

    Parameters
    ----------
    y : A year - integer

    Returns
    -------
    bool : True if the year can be divided by 400 or divided by 4 and not devided by 100,
    otherwise it returns False
        

    """
    if legalYear(y): # First checks if the year is a legal year by calling legalYear function
        if y%400==0: # Checks the statements for a leap year       
            return True
        elif y%100!=0 and y%4==0: # Checks the statements for a leap year
            return True
    return False
def legalDay(d,m):
    """
    The function gets a number of a day and a number of a month, and checks if 
    the day exists in the month, if it is it returns True, otherwise it returns 
    False
    it checks if the day is lower than the maximal days in month using
    days_in_month_list[m-1], to get it. And that the day is at least 1 and bigger,
    if so it is considered legal

    Parameters
    ----------
    d : day - an integer
    m : month - an integer

    Returns
    -------
    bool : if the day is in that month it returns True, returns False for anything else 

    """
    if d<=days_in_month_list[m-1] and d>=1: # Checks if the day is legal
        return True
    return False
def legalMonth(m):
    """
    The function gets the number of the month and checks if the number is 
    between 1-12 included, if so it is considered legal and it returns True, 
    otherwise it returns False

    Parameters
    ----------
    m : month - an integer

    Returns
    -------
    bool : True if the month is between 1 - 12 included, False for anything else

    """
    if m>=1 and m<=12: # Checks if the month is legal
        return True
    return False
def legalDate(date):
    """
    The function gets a list and checks if the elements in the list make a
    legal date using the functions legalYear, legalMonth, legalDay. It returns
    True if all the elements are legal and False for any other list

    Parameters
    ----------
    date : a list that describes the date, in placement 0 is the number of the 
    day, in placement 1 is the number of the month and in placement 2 is the
    number of the year 

    Returns
    -------
    bool : if the date is considered legal it returns True, otherwise it returns False

    """
    if len(date)!=3: # Checks if the length of the list is different from a date format and returns False if it is 
        return False
    if leapYear(date[2]): # Checks if the year is a leap year, by calling function leapYear and if so it puts 29 days in the placement of Fabruary in the global list days_in_month_list
        global days_in_month_list
        days_in_month_list[1]=29
    if legalMonth(date[1]) and legalYear(date[2]) and legalDay(date[0],date[1]): # Calls the functions legalYear, legalMonth, legalDay to determine if the date is legal
        return True
    return False
def monthsToBirthday(legal_birth_date,current_date):
    """
    The function gets a legal birth date and a current date, and returns how 
    many months are left for the next birthday

    Parameters
    ----------
    legal_birth_date : a legal birth date - a list in size 3 that is considered a legal date
    current_date : the current date - a list in size 3 that is considered a legal date

    Returns
    -------
    int - it calculates how many months are left for the following birthday and
    returns that integer

    """
    if(legal_birth_date[1]-current_date[1]>=0): # Checks if the birthday has not happend before the current date in this year, if it didnt it will return the reduction between the months of the current date to the birth date since thats how many months are left for the next birthday
        return legal_birth_date[1]-current_date[1] 
    return 12 + legal_birth_date[1]-current_date[1] # Since the birthday happend before the current date in this year, it will add 12 to the reduction between the months of the current date to the birth date and return it since thats how many months are left for the next birthday
def ageAtBirthday(legal_birth_date,current_date):
    """
    The function gets a legal birth date and a current date, and returns their 
    age in their next birthday

    Parameters
    ----------
    legal_birth_date : a legal birth date - a list in size 3 that is considered a legal date
    current_date : the current date - a list in size 3 that is considered a legal date

    Returns
    -------
    int - it calculates the age for the following birthday and
    returns that integer

    """
    if legal_birth_date[1]<current_date[1]: # If the birthday happend before the current date's month it will calculate the age by reducing the birth year from the current year and add 1 to the age and return it
                return current_date[2]-legal_birth_date[2] +1 # Calculate the age plus 1
    return current_date[2]-legal_birth_date[2] # Calculates the age since the birthday didnt happen before the current date's month, it will calculate the age by reducing the birth year from the current year and return it
def endAge(age):
    """
    The function gets a age and returns the right ending for that age by
    checking the units digit of the age and some other conditions

    Parameters
    ----------
    age : age - an integer

    Returns
    -------
    str - the required ending for the age

    """
    if age%10==1 and age!=11: # if the units digit of the age is 1 except when age is 11 it returns 'st'
        return "st"
    elif age%10==2 and age!=12: # if the units digit of the age is 2 except when age is 12 it returns 'nd'
        return "nd"
    elif age%10==3 and age!=13: # if the units digit of the age is 3 except when age is 13 it returns 'rd'
        return "rd"
    return "th" # For any other age returns 'th'
def main():
    """ 
    The entry function
    It gets as an input the day, month and year of a birth date and places 
    in a list that first checks if the date is legal, and if so prints how many
    months are left for the next birthday and their age with the right ending
    in the next birthday if the birthday happens in the current month it will 
    print congratulations and their age with the right ending in that birthday.
    If the age is illegal it will print illegal date
    """
    current_date = [10,5,2023] # a list that holds the elements of the current date
    d,m,y = eval(input("Enter your date of birth (day, month and year, with commas between them): ")) # Input of the day, month, year in that order
    if(legalDate([d,m,y])): # Checks if the elements of the date make it a legal date by calling the function legalDate, if its illegal it will print the required output
        age_at_birthday = ageAtBirthday([d,m,y], current_date) # Calculates the age of the next birthday using function ageAtBirthday and places it in variable age_at_birthday
        months_to_birthday = monthsToBirthday([d,m,y], current_date) # Calculates how many months are left to the next birthday using function monthsToBirthday and places it in variable months_to_birthday
        if months_to_birthday!=0: # Checks if the birthday doesn't happen in the current month, and if so prints the required output
            print("You will celebrate your {}{} birthday in {} months".format(age_at_birthday,endAge(age_at_birthday),monthsToBirthday([d,m,y], current_date)))
        else: # Since the birthday happens in the current month it prints the required output for it 
            print ("Congratulations for your {}{} Birthday".format(age_at_birthday,endAge(age_at_birthday)))
    else: # Since the date is considered illegal it prints that 
        print("Illegal Date")
#Starts the program
main()