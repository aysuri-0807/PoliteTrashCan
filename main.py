from Dependencies import *
import random 
import json 
import time

tolerance = 0 
split_VM = [] 
with open("phrases.json","r") as f:
    phrases = json.load(f) 


while "unicorn" not in split_VM :
    #sendMessage("Close")
    split_VM.clear()
    VoiceMessage = (listen()).lower() 
    split_VM = VoiceMessage.split() 
    if "please" not in split_VM and "unicorn" not in split_VM:
        print (phrases[tolerance]) 
        readAloud(phrases[tolerance]) 
        if tolerance < len(phrases)-1:
            tolerance += 1 
        else:
            tolerance = random.randint((len(phrases)-1))
    elif "unicorn" in split_VM:
        print ("Fun talking to you!")
        readAloud("Fun talking to you!")
    else:
        print ("Absolutely!")
        #sendMessage("Open")
        readAloud("Absolutely! AHHHHHHH")
        time.sleep(5)


    


#ser.close()