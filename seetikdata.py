from sys import exit #same thing as below
import pandas as pd
from json import load #imports json.load(file) so i only gotta type load(file), lazy developer syndrom
loop = True  #set the loop to "i exist"
pd.set_option('display.max_rows', None) #hopefully makes pandas show everything (hopefully)
pd.set_option('display.max_columns', None) #same thing as the above
choice = "Secret and never seen again value :o" #creates choice variable cuz syntax error
#didnt fix it, no suprise
def clearscreen(): #clears the screen in a dumb but effective way 
    print("Secret text :O") #:O
    print("whyd the heavy poop? cuz sandvich") #funny tf2 guy.. ok it wasnt funny
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
    print("")
#finally this hell is over
def mainmen(): #main menu, what'd you expect
    clearscreen()
    menloop = True #sets loop to true
    print("---MAIN MENU---") #text :D
    print("1. Viewed tiktoks") #shows every tiktok the user ssaw 
    print("2. Comments") #shows surs comments on videso
#tried 10 finger typing, looks like i had a stroke lol
    print("3. DMs") #Shows users dms
    print("4. Exit :(") #:(
    while menloop: #epik loop
        try: #tries and fails.. hopefully not
            global choice
            choice = int(input("Please select your option: ")) #global cause im a b!tch
#
#dumb error incoming
#  File "/home/philipp/seetikdata.py", line 80
#    global choice = int(input("Please select your option: ")) #global cause im #a b!tch
#SyntaxError: invalid syntax
#
#i dont know whats wrong :,)
#shoutout to gemini, i didnt realize global needed its own declaration 
        except ValueError: #except user is an idiot
            print("Not a valid number!") #yes, not valid
        if 1 <= choice <= 4: #checks if choice is 1-4, if not tells user to f0ck off 
            if choice == 1: #choice
                menloop = False #sets loop to false, i dunno what "break" is apparently
                viewedtiks() #not existing function, at least not at the time im writing these comments
            elif choice == 2:
                menloop = False
                comments()
            elif choice == 3:
                menloop = False
                dms()
            elif choice == 4:
                exit()
        else:
            print("you are dumb, no big suprise") #"roast" if you could call it one
def viewedtiks():
    df = pd.DataFrame(tikdata["Your Activity"]["Watch History"]["VideoList"])
    df["Date"] = pd.to_datetime(df["Date"])
    df_sorted = df.sort_values(by=["Date"], ascending=True)
    print("Okay here are all of your watched videos!")
    print(df_sorted)
    print("press enter to return to the main menu")
    input()
    mainmen()
def comments(): #why dont it show the content :sob:
    df = pd.DataFrame(tikdata["Comment"]["Comments"]["CommentsList"]) #dont fucking know whats happening here but its "working" (i guess?)
    df["date"] = pd.to_datetime(df["date"])
    df_sorted = df.sort_values(by=["date"], ascending=True)
    print("Okay here are all of your comments!")
    print(df_sorted) #shows the content now :D
    print("press enter to return to the main menu")
    input()
    mainmen()
def dms():
    # Access the ChatHistory, which is a dictionary of conversations
    chat_history_dict = tikdata["Direct Message"]["Direct Messages"]["ChatHistory"]
    all_messages = []

    # Iterate through the values of the ChatHistory dictionary.
    # Each value is a list of messages for a single chat.
    for messages_list in chat_history_dict.values():
        all_messages.extend(messages_list)
    
    # Create the DataFrame from the flattened list of all messages
    df = pd.DataFrame(all_messages)

    # Convert the 'Date' column to a datetime object.
    df["Date"] = pd.to_datetime(df["Date"])
    
    df_sorted = df.sort_values(by='Date', ascending=True)

    print("Okay, here is all of your DM history:")
    print(df_sorted)
    print("Press enter to return to the main menu")
    input()
    mainmen()
while loop: #epik loop's brother!
        try: #hes trying again, put him out of his misery
            print("please put in your path and hit enter!") #hide the pain, harold
            path = input() #sets variable path to input

            with open(path, "r") as file: #opens the file...
                tikdata = load(file) #...and loads it's content
            loop = False #what is "break"? never heard of it
        except FileNotFoundError: #sanity check for the user incoming
            print("are you sure you entered the correct path? (has to be a valid python path, meaning C:backslash would be with double backslash") #hope he aint dumb
            

print("warning: this script can leak your personal data, pay attention what menu you click into if you record this!") #important for people who are youtubers, im a small dev tho so i doubt anyone cares
print("press enter to continue") #yes.
input() #blank input
clearscreen() #most dumb way to handle it but it works
mainmen() #the all awaited main menu
