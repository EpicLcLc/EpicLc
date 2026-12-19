import random
import time
Ai_Level = 1
# Fnaf Movement
# rolls a changwe from 1 to 20 and if it hits its number or less, walk
ch = {"Finni": (Ai_Level, 1), "EpicLc": (Ai_Level, 1)}

class path:
    def test():
        if root.move == 1: ch["Finni"] = (Ai_Level, 2)
        else:
            while root.move == 1:
                print("a")


        ch["Finni"] = (Ai_Level, 2)
        print(ch)

class root:
    def invert1_20(n):
        return 21 - n



    def trymove(c):
        movement_roll = root.invert1_20(random.randint(1, 20))
        if movement_roll <= c:
            return True
        else: 
            return False

    def move(c):
        try:
            if root.trymove(ch[c][1]) == True:
                return 1
            else:
                return 0
            
        except KeyError:
            print(f"Error: Name '{c}' doesnt Exist.")
    re = 0

rt = root
ph = path

ph.test()