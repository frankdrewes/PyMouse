#
import pyautogui as pag
import random
import time

while True:
    x = random.randint(50,500)
    y = random.randint(50,500)
    
    time_delay = random.randint(10,15)
    print(f' time= {time_delay} x= {x} y= {y}')
    
    pag.moveTo(x,y,3)
    
    time.sleep(time_delay)
    