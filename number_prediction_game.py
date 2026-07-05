import random





def easymode():
    try:
        print("ENTER A NUMBER FROM 0 TO 25: ")
        guess=int(input())

        if(answer==guess):
            print("Right answer but at what cost")

        elif(answer<guess):
            print("youre too high")
            easymode()

        elif(answer>guess):
            print("youre too back")
            easymode()
    except ValueError:
        print("###PLEASE ENTER A NUMBER###")
        easymode()






def hardmode():
    tries=0
    try:
        
        while (tries<5):
            print("ENTER A NUMBER FROM 0 TO 25: ")
            guess=int(input())

            if(answer==guess):
                print("Right answer but at what cost")
                break

            elif(answer<guess):
                print("youre too high")
                tries+=1
                if tries==5:
                    print("out of tries")

            elif(answer>guess):
                print("youre too back")
                tries+=1
                if tries==5:
                    print("out of tries")

    except ValueError:
        print("###PLEASE ENTER A NUMBER###")
        hardmode()
            
        
        


print("***********************************************")
print("***********************************************")
print("****                RANDOM                 ****")
print("****                NUMBER                 ****")
print("****              PREDICTION               ****")
print("***********************************************")
print("***********************************************")

answer=random.randint(0,24)
print(answer)




def premode():
    print("PRESS 1 FOR EASY MODE    PRESS 2 FOR HARD MODE   PRESS 3 FOR HELP")
    mode=int(input())

    if mode==1:
        easymode()

    elif mode==2:
        hardmode()

    elif mode==3:
        print("EASY MODE HAVE UNLIMITED TRIES,HARD MODE HAVE ONLY 5 TRIES")
        premode()

premode()


