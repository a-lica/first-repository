#number guessser

import random
'''
print("vitaj!")

print("chces pokracovat?")

ans = input()

if ans== "ano":
    print("super! podme na to!")
    print("vyberiem si náhodné číslo od 1 do 100 a ty ho budeš hádať")
    print("zadaj svoj typ:")
else:
    print(":(")
'''
hadane = random.randint(1,5)
zadane = int(input())

def hadanie():
    global zadane
   
    if zadane != hadane:
        print("bohuziaľ nesprávne:(")
        print("máš ďalší pokus:")
        print(hadane)
        zadane = int(input())

    else:
        print("super, uhádol si!")
            
        
hadanie() 

while zadane != hadane:
    
    hadanie()