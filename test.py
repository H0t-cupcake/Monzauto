from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.relative_locator import locate_with
import time
import re
    
driver = webdriver.Firefox()

from automation import StartZoo,EndZoo,Buy,PanelOver, PanelTask, Countanimal


StartZoo(driver,"natrob","yopzoo")

print(Countanimal(driver,'Alpa'))


'''
li = PanelOver(driver,10)
PanelTask(driver)
if 'Fourmi rousse' in li:
    adress = "https://monzoo.net/achat_animaux.php?t=1&vtemp=1004&v=4"
    Buy(driver,'fourmi rousse',adress,48,0)

if 'Carpe koi' in li:
    adress = "https://monzoo.net/achat_animaux.php?t=1&vtemp=1001&v=1"
    Buy(driver,'Carpe koi',adress,48,0)
'''
    
EndZoo(driver)

