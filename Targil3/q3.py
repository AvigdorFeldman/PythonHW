def Transpose(bus_mat):
    """
    The function gets a matrix and returns the transposed matrix

    Parameters
    ----------
    bus_mat : a matrix of integers

    Returns
    -------
    bus_matT : The transposed matrix of bus_mat - a matrix of integers

    """
    bus_matT=[] # Creates an empty matrix, will be the transposed matrix of bus_mat
    if bus_mat==[]: # Checks if bus_mat is an empty matrix, and if so returns an empty matrix
        return bus_matT
    for i in range(len(bus_mat[0])): # Runs the loop till i will have the number of columns in bus_mat
        row_i=[] # An empty list, will have the row (collumn of bus_mat)
        for j in range(len(bus_mat)): # Runs the loop till j becomes the number of rows in bus_mat
            row_i.append(0) # Inserts 0 to row_i
        bus_matT.append(row_i) # Inserts row_i to bus_matT
    for i in range(len(bus_mat)): # Runs the loop till i will have the number of rows of bus_mat
        for j in range(len(bus_mat[0])): # Runs the loop till j will have the number of columns in bus_mat
            bus_matT[j][i] = bus_mat[i][j] # Puts the values of the bus_mat to bus_matT in a transposed way
    return bus_matT # Returns the transposed matrix
def main():
    """
    The entry function. It builds a bus schedule matrix as an input, prints the
    schedule with matrix and the number of stations and prints the following:
    1. The stations with no collection for more than two hours (if there are any). 
    2. The drivers that have two or more stations in one hour (if there are any).
    3. The drivers that drive three hours in a row (if there are any).
    It used the function Transpose to transpose the bus matrix to do the last two
    requests.

    """
    station_num = 5 # The number of stations is assigned to variable station_num, in this example there are requested to be only five stations, therfore the value of the variable is 5    
    
    Bus=[] # An empty matrix of bus schedule
    for i in range(station_num): # Runs the loop for till i gets to station_num - 1 (runs 5 times)
        row=[] # An empty row to be inserted after the values of the row are inputted into Bus
        print("Enter the number of the drivers for station",i+1,":") # Prints the number of the station (row)
        for j in range(6): # Runs the loop 6 times, since the time the bus company works is between 10:00 to 15:00 included means there are 6 columns
            row.append(eval(input("In 1{}:00: ".format(j)))) # Inserts the inputed value (the driver's number) to row
        Bus.append(row) # Inserts row to matrix Bus
    schedule = ["10:00","11:00","12:00","13:00","14:00","15:00"] # A list of the times of the schedule
    station_lst =["station "]*station_num # Creates a string list in the size of station_num
    for i in range(len(station_lst)): # Runs the loop for the amount of elements in station_lst (5 times)
        station_lst[i]+=str(i+1)    # Adds the number of the station to each element in station_lst
        if i<1 or i>2: # Checks if i is different from 1 and 2 to add ':' in the end of station_lst[i], and if not it will add space (' ')
            station_lst[i]+=":"
        else:
            station_lst[i]+=" "
    print("\t      ",end=' ' ) # Adds space for formated printing
    for x in schedule: # Prints each value of the elements in schedule in a formated printing
        print("%5s"%x,end='     ')
    print() # Starts a new line
    for i in range(len(Bus)): # Runs the loop for all the rows in Bus
        print(station_lst[i],end='') # Prints the value of station_lst[i] in the same row
        for j in range(len(Bus[0])): # Runs the loop for each column in Bus
            print("%4d"%Bus[i][j],end='      ') # Formated printing of each value in matrix Bus
        print() # Starts a new line
    #no_Collect(station_lst, Bus) # Calls function no_Collect to get the counter list of which stops wasn't collection for 2 times in a row, puts it in list lst_no_collect_2
    print("\nThe stations with no collection for more than two hours are:") # Prints the headline for the first request
    for i in range(len(station_lst)): # Runs the loop for the number of stations
        for j in range(len(Bus[i])-1): # Runs the loop for each column in Bus except the last
            if Bus[i][j+1]==0 and Bus[i][j]==0: # Checks if there are 2 consecutive 0 in the same row of a station, and if so it prints that station and it's number
                print("station number",i+1) 
        if Bus[i][-2]==0 and Bus[i][-1]==0: # Checks if there are 2 consecutive 0 in the same row of a station in the last two columns, and if so it prints that station and it's number
            print("station number",i+1) 
    BusT=Transpose(Bus) # Calls function Transpose to put the trasposed matrix of Bus into matrix BusT
    print("\nThe drivers that have two or more stations in one hour are:") # Prints the headline for the first request
    for T in BusT: # Runs the loop for each row on BusT
        cnt1=0 # Creates a counter called cnt1 and sets it's value to 0, later on will be used to check if a driver's number was already printed
        for i in range(len(T)): # Runs the loop for the number of the rows
            if cnt1==0 and T.count(T[i])>1: # Checks if T[i] (a driver) appears on the same row more than once and if so it prints T[i] (the driver's number) and adds 1 to cnt1, so that driver won't be printed again
                if(T[i]!=0):
                    print("driver number", T[i])
                    cnt1+=1
    print("\nThe drivers that drive three hours in a row are:")
    for i in range(len(BusT)-3): # Runs the loop 4 times, because the number of columns is 6
        cnt2=0 # Creates a counter called cnt2 and sets it's value to 0, later on will be used to check if a driver's number was already printed
        for j in range(1,11): # Runs the loop for 10 times, j will indicate the number of the driver
            if cnt2==0 and j in BusT[i] and j in BusT[i+1]and j in BusT[i+2] : # Checks if driver j is in 3 consecutive rows of BusT (columns of Bus) and if so it prints driver j and adds 1 to cnt2, so that driver won't be printed again
                print("driver number",j)
                cnt2+=1
# Starts the program
main()
