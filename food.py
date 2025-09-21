#Helpers

def write_file(foods):

    import datetime
    import os 

    try:
        with open("foods.txt","a")as f:
            date_str = datetime.datetime.now().strftime("%Y/%m/%d %H:%M")
            if os.path.getsize("foods.txt")==0:
                f.write(date_str+"\n")
                f.write("\n".join(foods))
            else:
                f.write("\n"*2+date_str+"\n")
                f.write("\n".join(foods))
        return True
    except:
        return False


#def read_file():
    #TO DO


###############################
##### Main program

def choose_food():
    import random
    food = "" #number of food in the draw
    foods = [] #array containing the food options
    i = 0 #flag to stop the buckle. Not logical to show number of food.
    k = 0 #number of food to be picked from draw.
    BOLD_BLUE = '\033[1;34m'
    RESET = '\033[0m'

    while i >= 0:
        print(BOLD_BLUE + "Please add a food. PRESS ENTER TO EXIT \n" + RESET )
        
        food = input(f"Food n# {len(foods)+1}: " )

        if(len(food) == 0):
            i = -1
        else:
            foods.append(food)
    

    while(k < 1 or k > len(foods)):
        try:
            k=int(input("How many foods do you want to pick in the draw?: "))
        except ValueError:
            print("please enter a valid number")
            k = 0
    
    print(f"The foods to be choosen today will be: {random.sample(foods,k)}")

    write_file(foods)


choose_food()
            
        ##TASKS
        #1) Read files to retrieve lists
        #2) Create a menu where the program doesnt end, but let you choose a previous food lists to iterate over again based on a date or a food in specific.
        #3) Option to choose N foods in the whole list (since food.txt was created)
        #4) OR DO NOTHING AND MOVE ON. :)
        
        #HINT: Use Readline() function to work with files, use Date library to parse dates. May be useful to use RegEx expressions to filter (use a filter function) lists that contains certain food/