# !/usr/bin/env python3
# -*- coding: utf-8 -*-
# @File    : Mouse.py
# @Date    : 2024-06-17 10:45:00
# @Author  : FrankDrewes
# @Version : 1.0
# @Contact :    
# @License : GPLv3
# @Desc    : Move mouse randomly
    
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
    