from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.relative_locator import locate_with
import time
import re


def StartZoo(driver,pseudo,password):

    driver.get("https://monzoo.net")
    
    
    # Entrer l'identifiant et le mot de passe
    driver.find_element(By.NAME, "pseudo").send_keys(pseudo)
    driver.find_element(By.NAME, "passe").send_keys(password)
    driver.find_element(By.NAME, "Submit").click()





def EggTask(driver,n1,n2,n3,n4):

    driver.get("https://monzoo.net/labo.php")

    if driver.find_elements(By.XPATH,"//div[contains(., 'Vous devez construire')]"):
        return

    #listes de listes des oeufs de rareté i [[commun 1,commun 2][rare 1 , rare 2 , rare 3]]
    listoeuf = [ driver.find_elements(By.XPATH,f"//img[contains(@src, 'images/labo/{i}.jpg')]") for i in range(1,5) ]
    listoeuffele = [ driver.find_elements(By.XPATH,f"//img[contains(@src, 'images/labo/{i}_.jpg')]") for i in range(1,5) ]

    nboeuf = (n1,n2,n3,n4)

    for i,j in zip(range(4),nboeuf):
        while (len(listoeuf[i]) + len(listoeuffele[i]))<j:
            driver.get("https://monzoo.net/incubation.php")
            driver.find_element(By.ID, f"oeuf{i+1}").click()
            driver.find_element(By.ID, "image").click()
            listoeuf[i].append("new")

   
def SpyTask(driver):

    driver.get("https://monzoo.net/espion.php")

    if driver.find_elements(By.XPATH, "//input [contains(@value, 'Envoyer votre espion')]"):
        driver.find_element(By.XPATH, "//input [contains(@value, 'Envoyer votre espion')]").click()

    #super espion (pas en maj non-classique)  
    if driver.find_elements(By.XPATH, "//input [contains(@value, 'Envoyer votre super espion')]"):
        driver.find_element(By.XPATH, "//input [contains(@value, 'Envoyer votre super espion')]").click()
    

def ExploTask(driver):

    driver.get("https://monzoo.net/explorateur.php")

    nbexpl = driver.find_element( By.XPATH, f"(//strong)[{1}]" ).text.split()[0]
    for i in range(int(nbexpl)):
        raté = True
        nbzone = 0
        while raté:
            zone = driver.find_elements(By.XPATH,"//div[contains(@style, 'position:absolute')]")[nbzone]
            if zone.find_elements(By.XPATH, "./*") : #si la zone possède un sous élément (croix rouge en l'occurence)
                nbzone += 1
            else :
                raté = False
        zone.click()


def FoodTask(driver,sante):

    driver.get("https://monzoo.net/bureau4.php")

    hpbar = driver.find_elements(By.XPATH,"//div[contains(@style, 'background-image:url(images/barre')]")[1]
    width = hpbar.get_attribute("style").split()[1]
    pourcent = float(width.strip("%;"))
    if pourcent<sante:
        stockfood = int(driver.find_element( By.XPATH, "(//strong)[5]" ).text)
        foodrate = int(driver.find_element( By.XPATH, "(//strong)[7]" ).text)
        add_stock = driver.find_element(By.NAME, "add_stock")
        add_stock.send_keys(Keys.CONTROL, "a")
        add_stock.send_keys(Keys.BACKSPACE)
        add_stock.send_keys(str(100-stockfood-foodrate))
        driver.find_element(By.NAME, "button").click()


def ShopTask(driver):

    driver.get("https://monzoo.net/bureau4.php")

    for i in range (4):
        stock = driver.find_element( By.XPATH, f"(//strong)[{8+i}]" ).text
        if int(stock) <= (500*(i+1)):
            add_snack = driver.find_elements(By.XPATH, f"(//input[contains(@id, 'textfield4')])")[2*i]
            add_snack.send_keys(Keys.CONTROL, "a")
            add_snack.send_keys(Keys.BACKSPACE)
            add_snack.send_keys(str(500*(i+1)))
            driver.find_element(By.XPATH, f"(//input[contains(@id, 'button{i+2}')])").click()


def PanelOver(driver,N):
    #ou égal
    driver.get("https://monzoo.net/pannel1-2.php")
    driver.find_element(By.XPATH, f"(//input[contains(@type, 'submit')])").click()
    panelist = [i.text.split(" - ")[0].replace(' mâle','').replace(' femelle','') for i in driver.find_elements(By.XPATH, "(//li)")]
    overpop = []
    for i in panelist:
        if panelist.count(i)>=N and i not in overpop:
            overpop.append(i)


    return(overpop)



def PanelTask(driver):

    if not driver.find_elements(By.XPATH, "(//div[contains(., 'Panel')])"):
        return
    driver.get("https://monzoo.net/pannel1-2.php")
    driver.find_element(By.XPATH, "(//input[contains(@type, 'submit')])").click()
    driver.find_element(By.XPATH, "(//input[contains(@type, 'submit')])").click()
    

def BuyFromEnc(driver,animal,nbmales,nbfemales):

    driver.find_element(By.XPATH, "(//input[contains(@value, 'Achetez')])").click()
    for i in range(nbmales):
        # Mâles
        choix = driver.find_element(By.NAME, "choix["+animal.lower()+"1]")
        Select(choix).select_by_value("1")
        driver.find_element(By.NAME, "Submit").click()
        if driver.find_elements(By.NAME, "Submit"):
            driver.find_element(By.NAME, "Submit").click()
        driver.find_element(By.XPATH, "(//input[contains(@value, 'Achetez')])").click()
    for i in range(nbfemales):
        # Femelles
        choix = driver.find_element(By.NAME, "choix["+animal.lower()+"2]")
        Select(choix).select_by_value("1")
        driver.find_element(By.NAME, "Submit").click()
        if driver.find_elements(By.NAME, "Submit"):
            driver.find_element(By.NAME, "Submit").click()
        driver.find_element(By.XPATH, "(//input[contains(@value, 'Achetez')])").click()
    return

def BuyBatch(driver,animal,nbmales,nbfemales):
    SellX(driver,animal,CountMaleFemale(driver,animal)[0])
    NbTurnsM=int(nbmales/50)
    NbTurnsF=int(nbfemales/50)

    BuyFromEnc(driver,animal,nbmales%50,0)
    if nbfemales%50+nbmales%50>50 or NbTurnsM+NbTurnsF != 0:
        SellX(driver,animal,nbmales%50)

    BuyFromEnc(driver,animal,0,nbfemales%50)
    if NbTurnsM + NbTurnsF != 0:
        SellX(driver,animal,nbfemales%50)

    for i in range(NbTurnsM):
        if i != 0:
            SellX(driver,animal,50)
        BuyFromEnc(driver,animal,50,0)
        
    for i in range(NbTurnsF):
        if i != 0:
            SellX(driver,animal,50)
        BuyFromEnc(driver,animal,0,50)
    
    return




def CountMaleFemale(driver,animal):

    if not driver.find_elements(By.XPATH, "(//div[contains(., 'Panel')])"):
        return
    driver.get("https://monzoo.net/pannel1-2.php")
    paneligne = driver.find_element(By.XPATH, f"(//tr[contains(.,'{animal}') and contains(@bgcolor,'FDF0DF')])")
    totmale = 0
    totfemale = 0
    for i in range(6,8):
        totmale += int(paneligne.find_elements(By.XPATH,"(.//span)")[i].text)
    for i in range(8,10):
        totfemale += int(paneligne.find_elements(By.XPATH,"(.//span)")[i].text)
    return ([totmale+totfemale,totmale,totfemale])


def GetToEnc(driver,animal):

    if not driver.find_elements(By.XPATH, "(//div[contains(., 'Panel')])"):
        return
    driver.get("https://monzoo.net/pannel1-2.php")
    paneligne = driver.find_element(By.XPATH, f"(//tr[contains(.,'{animal}') and contains(@bgcolor,'FDF0DF')])")
    paneligne.find_elements(By.XPATH,"(.//a)")[1].click()


def SellSex(driver,animal,n,sex):

    if sex=='M':
        colorcode='e2ebdf'
    if sex=='F':
        colorcode='fdd7d2'
    if sex=='X':
        colorcode='d'

    GetToEnc(driver,animal)

    titre = driver.find_elements(By.XPATH, f"(//tr[contains(.,'{animal}')])")[3]

    line = titre.find_element(By.XPATH, "./following-sibling::*[1]")
    tot = 0
    allFemales=line.find_elements(By.XPATH, f".//td[contains(@bgcolor,'{colorcode}')]") #.// = tous les sous elements
    nbF=len(allFemales)

    while tot < n:

        for i in range(min(nbF,n-tot)):
            allFemales[i].find_element(By.XPATH, ".//img").click()
            tot += 1

        #line change
        if tot!=n:
            line = line.find_element(By.XPATH, "./following-sibling::*[1]")
            allFemales=line.find_elements(By.XPATH, f".//td[contains(@bgcolor,'{colorcode}')]")
            nbF=len(allFemales)

    driver.find_element(By.NAME, "button").click()
    driver.find_element(By.NAME, "vente").click()

    return


def SellF(driver,animal,n):
    SellSex(driver,animal,n,'F')
    return


def SellM(driver,animal,n):
    SellSex(driver,animal,n,'M')
    return


def SellX(driver,animal,n):
    SellSex(driver,animal,n,'X')
    return


def Intendance(driver):
    if not driver.find_elements(By.XPATH, "(//div[contains(., 'Intendance')])"):
            return
    driver.get("https://monzoo.net/animaux.php")
    driver.find_element(By.XPATH, "(//input[contains(@value, 'Mettre à niveau')])").click()


def EndZoo(driver):
    driver.quit()

