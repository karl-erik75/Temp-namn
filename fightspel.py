import time

global namn
global land
land = True
import random
global age
global kr


loop = True 
#båtar
#---------------------------------------------------------------------------------------------
ro_båt = False
fiske_båt = False
small_krigs_skep = False
#---------------------------------------------------------------------------------------------
kr = 1500
#fiske spön
#---------------------------------------------------------------------------------------------
global spö_bg
global spö_ny
global spö_prem
spö_bg = False
spö_ny = False
spö_perm = False
#---------------------------------------------------------------------------------------------
def läs_int(prompt="Ange ett heltal: "):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Inte ett heltal. Försök igen.")
#---------------------------------------------------------------------------------------------



global svärd
svärd = False
global knivar
knivar = False
global spjut
spjut = False
global pilbåge
pilbåge = False
global flintlock
flintlock = False
global musket
musket = False
global blunderbuss
blunderbuss = False
bandage = 0
första_hjälpen = 0
spjut = 0
knivar = 0


#saker (kommer att sortera snart/karnse)





#affärer#
#-----------------------------------------------------------------------
def båt_affär1():
    global kr
    global ro_båt
    print("\033c", end="")
    print("du har", kr)
    frå = input(" du kan köpa en (ro båt) eller gå (bort)")
    if frå == "ro båt":
        ro_båt_fråga = input("vill du sköpa en robåt för 700? (ja), (nej) eller skriv (info) om du vill ha info om båten")
        if ro_båt_fråga == "info":
            input("En robåt rymer 5 personer, 5 föremål och 10 fiskar.")
            båt_affär1()
        elif ro_båt_fråga == "ja":
            if kr - 700 < 0:
                print("sorry broshan du är för fatig 😮‍💨")

            elif kr - 700 > 0:
                if ro_båt == True:
                    print("du har redan en ro båt")
                else:
                    kr -= 700
                    ro_båt == True
                    input("DU ÄGER EN RO BÅT NUU!!!!!!")
                
        

        elif ro_båt_fråga == "nej":
            input("du ångrar dig")
            båt_affär1()

        else:
            print("du skrev något fell skriv bara det som fins inom parenteserna")
            båt_affär1()

    elif frå == "bort":
        fråga_land1()

    else:
        print("du skrev något fell skriv bara det som fins inom parenteserna")
        båt_affär1()
#-----------------------------------------------------------------------

#-----------------------------------------------------------------------
def general_store1():
    print("\033c", end="")
   
    #globals
    #------------------------------
    global bandage
    global första_hjälpen
    global spjut
    global knivar
    global svärd
    global pilbåge
    global flintlock
    global musket
    global blunderbuss
    global spö_perm
    global spö_ny
    global spö_bg
    #------------------------------
    global kr
    print("du har", kr)
    fråga = input("vad söker du efter (läkemedel), (vapen), (fiske spö), (krut vapen) eller (övriga grejer) skriv (bak) om du vill till baka: ")
    #-----------------------------
    #--------------------------------------------------------------
    if fråga == "läkemdel":
        fråga2 = input("inom läkemdlet så kan du sköpa (bandage)(första hjälpen) (bak) om du vill till baka: ")
        if fråga2 == "bandage":
            fråga3 = input("är du säker du vill köpa bandage för 5 styk `den läker 25 hp av dit 100 hp  (ja) eller (nej): ")
            if fråga3 == "ja":
                #-----------------------------------------------
                multi1 = läs_int ("hur många vill du köpa: ")
                kostnad = multi1 * 5
                if kostnad > kr:
                    input("du har inte nog mycket pengar för att köpa så många")
                else:
                    print("du har köpt", multi1, "styck bandage")
                    bandage += multi1
                    kr -= kostnad
                #-----------------------------------------------


            
        elif fråga2 == "första hjälpen":
            fråga3 = input("är du säker att du vill köpa första hjälpen för 25 styck `den läker 80hp av dit 100 hp`(ja) eller (nej): ")
            if fråga3 == "ja":
            #-----------------------------------------------
                multi2 = läs_int ("hur många vill du köpa: ")
                kostnad = multi2 * 25
                if kostnad > kr:
                    input("du har inte nog mycket pengar för att köpa så många")
                else:
                    print("du har köpt", multi2, "styck första hjälpen")
                    första_hjälpen += multi2
                    kr -= kostnad
            #-----------------------------------------------

        elif fråga2 == "bak":
            print("\033c", end="")
            general_store1()
    #-------------------------------------------------------------------------------------------
    #-------------------------------------------------------------------------------------------
    elif fråga == "vapen":
        fråga2 = input("dom vapen som fins är (spjut), (svärd), (kniv), (pilbåge) skriv (bak) om du vill till baka: ")
        #---------------------------------------------------------------------------------------------
        if fråga2 == "spjut":
            fråga3 = input("är du säker du vill köpa ett spjut som  kostar 20 styck och gör 25 skada i slag och 40 skada om kastat (ja) eller (nej): ")
            if fråga3 == "ja":
            #-----------------------------------------------
                multi3 = läs_int ("hur många vill du köpa: ")
                kostnad = multi3 * 20
                if kostnad > kr:
                    input("du har inte nog mycket pengar för att köpa så många")
                else:
                    print("du har köpt", multi3, "styck spjut")
                    spjut += multi3
                    kr -= kostnad
            #-----------------------------------------------
        #---------------------------------------------------------------------------------------------
        elif fråga2 == "svärd":
            fråga3 = input("är du säker du vill köpa ett svärd som  kostar 40 och gör 30 skada (ja) eller (nej): ")
            if fråga3 == "ja":
            #-----------------------------------------------
                if svärd == False and kr >= 40:
                    svärd = True
                    kr -= 40
                    input("du har ett svärd nu!!!")

                else:
                    input("du har inte nog mycket pengar du behöver 40")


            elif fråga3 == "nej":
                input("du valde att inte köpa något")
                print("\033c", end="")
            #-----------------------------------------------
        #---------------------------------------------------------------------------------------------
        elif fråga2 == "kniv":
            fråga3 = input("vill du köpa en kniv för 10 styck och gör 10 skada i slag och 15 kastat (ja) eller (nej): ")
            if fråga3 == "ja":
            #-----------------------------------------------
                multi4 = läs_int ("hur många vill du köpa: ")
                kostnad = multi4 * 10
                if kostnad > kr:
                    input("du har inte nog mycket pengar för att köpa så många")
                else:
                    print("du har köpt", multi4, "styck knivar")
                    knivar += multi4
                    kr -= kostnad
            #-----------------------------------------------
        #---------------------------------------------------------------------------------------------
        elif fråga2 == "pilbäge":
            fråga3 = input("är du säker du vill köpa en pilbåge för 50 som gör 25 skade pär skott (ja) eller (nej): ")
            if fråga3 == "ja":
                #-----------------------------------------------
            
                if pilbåge == False and kr >= 50:
                    kr -=50
                    input("du köpte en pilbåge för 50!")
                    pilbåge = True

                

                else:
                    input("du har för lite pengar du behöver mins 50")
                    print("\033c", end="")
                #-----------------------------------------------
                

            elif fråga3 == "nej":
                input("du valde att inte köpa något")
                print("\033c", end="")
        #---------------------------------------------------------------------------------------------
        elif fråga2 == "bak":
            print("\033c", end="")
            general_store1()
        else:
            print("du skrev något fell skriv bara det som fins inom paranteserna")
            print("\033c", end="")
            general_store1()
            
    #-------------------------------------------------------------------------------------------
    #-------------------------------------------------------------------------------------------
    elif fråga == "fiske spö":
        fråga2 = input("vill du köpa ett fiskö spö (ja) eller (nej): ")
    #------------------------------------------------------------------
        if fråga2 == "ja":
            fråga3 = input("är du säker du vill köpa ett fiske spå för 20 kr?(ja), (nej) eller (bak): ")
            if fråga3 == "ja":
        
                if spö_bg == False and kr >= 20:
                    kr -= 20
                    spö_bg = True
                    print("du äger ett fiske spö nu!")
                    fråga_land1()

                else:
                    print("du har inte nog mycket pengar du behöver 20")
                    general_store1()


            elif fråga3 == "nej":
                input("du valde att inte köpa något")
                print("\033c", end="")

                    
    #-------------------------------------------------------------------------------------------
            else:
                input("du skrev något fell skriv bara det som fins inuti parenteserna!")
                print("\033c", end="")
    #------------------------------------------------------------------
        elif fråga2 == "bak":
            print("\033c", end="")

        else:
            print("\033c", end="")
            general_store1()
    #-------------------------------------------------------------------------------------------
    #-------------------------------------------------------------------------------------------
    elif fråga == "krut vapen":
        fråga2 = input("du kan välga melan desa krut vapen (flintlock), (musket), (blunderbuss) skriv (bak) om du vill till baka: ")
        if fråga2 == "flintlock":
            fråga3 = input("är du säker du vill köpa en fintlock för 70 som gör 75 skada (ja) eller (nej) ")
            if fråga3 == "ja":
            
                if  flintlock == False and kr >= 70:
                    kr -= 70
                    flintlock = True 
                    input("du äger en flintlock nu!")
                    print("\033c", end="")

                else:
                    print("du har inte nog mycket pengar du behöver 70")






            elif fråga3 == "nej":
                input("du valde att inte köpa något")
                print("\033c", end="")
        
        elif fråga2 == "musket":
            fråga3 = input("är du äker du vill köpa en musket för 150 som gör 120 skada (ja) eller (nej) ")
            if fråga3 == "ja":
            
                if musket == False and kr >= 150:
                    kr -= 150
                    musket = True
                    input("du äger en musket nu ")
                    print("\033c", end="")

                else:
                    input("du har inte pengarna nog för att köpa dena produkt")
                    print("\033c", end="")


                
                    

            elif fråga3 == "nej":
                input("du valde att inte köpa något")
                print("\033c", end="")
        elif fråga2 == "blundebuss":
            fråga3 = input("är du söker du vill köpa en blunderbuss för 125 som gjör 170 skada närvid men mycket mindre längre bort (ja) eller (nej): ")
            if fråga3 == "ja":
            
                if blunderbuss == False and kr >= 125:
                    kr -= 125
                    blunderbuss = True
                    input("du har en blunderbuss nu!! ")
                    print("\033c", end="")

                else:
                    input("du har inte nog mycket pengar för att köpa det här du behöver 125")


            elif fråga3 == "nej":
                input("du valde att inte köpa något")
                print("\033c", end="")

        elif fråga2 == "bak":
            input("du valde att inte köpa något")
            print("\033c", end="")     
        else:
            general_store1()
            print("\033c", end="")   
    #-------------------------------------------------------------------------------------------
    elif fråga == "baka":
        print("\033c", end="")
        fråga_land1()
    else:
        input("du skrev något fell! skriv bara det som fins inom parenteerna")
        print("\033c", end="")
        general_store1()
#-----------------------------------------------------------------------










#-----------------------------------------------------------------------
def fråga_land1():
    print("")
    frå = input("vart vill du gå nu? du kan skriva (affär), (arbete), (båt affär), (lager), (försäljare): ")
    
    if frå == "affär":
        general_store1()
        

    elif frå == "båt affär":
        båt_affär1()

    elif frå == "arbete":
        arbete()

    elif frå == "lager":
        lager()

    elif frå == "försäljare":
        print("wip")

    else:
        print("du skrev något fell skriv bara det som fins inom parenteserna!")
        fråga_land1()
#-----------------------------------------------------------------------

#-----------------------------------------------------------------------
def lager():
    print("i dit lager så har du")
    print ("du har", bandage, "st bandage")
    print ("du har", första_hjälpen, "st bandage")
    print ("du har",spjut, "st pjut")
    print ("du har", knivar, "st bandage")
    if svärd == True:
        print ("du har ett svärd")

    if pilbåge == True:
            print ("du har en pilbåge")
    
    if flintlock == True:
            print ("du har en flintlock")
    
    if musket == True:
            print ("du har en musket")
    
    if blunderbuss == True:
            print ("du har en blunderbuss")
    
    if spö_perm == True:
            print ("du har ett premium fiske spö")
    
    if spö_ny == True:
            print ("du har ett nyt fiske spö")
    
    if spö_bg == True:
            print ("du har ett bagagnad fiske spö")
    fråga_land1()
#-----------------------------------------------------------------------
    
def arbete():
    jobb = input("vad vill du gjöra? (jaga) (fiska) eller (plundra): ")

    if jobb == "jaga":
        jaga()

    elif jobb == "fiska":
        fiska()
        

    elif jobb == "plundra":
        plundra()

    else:
        print("\033c", end="")
        print("du skrev något fel skriv bara det som fins inom parenteserna")



def jaga():
    tid = random.randint(3,8)
    print("du valde att jaga!")
    input("du börjara vänta i en skog effter djur")
    
    djur_jaga()

def djur_jaga():
    print("\033c", end="")
    print("DU SER någott djur liknande")
    val = input("vill du jaga det djuret? (ja) eller (nej): ")

    if val == "ja":
        while True:
            pist_jag = input("du kan bara använda en musket för att jaga. (ja) eller (nej): ")
            global kr

            if pist_jag == "ja" and musket == True:
                input("du sköt djuret och du går up till den")
                input("du märker att du sköt en person med en pälsdräckt!")
                input("han hade 30 euro på sig och du tog det")
                kr += 30
                input("du har nu", kr)
                fråga_land1()

            else:
                input("du har ingeting att jaga med, du kan bara navända en musket")
                fråga_land1()


    
    



def fiska():
    print("\033c", end="")
    print("du gick ut för att fiska 🐟")
    if spö_bg == True:
        print("nu är det bara att vänta...")
        for i in range(5, 0, -1):
            time.sleep(0.5)

        input("DU FUCK NAP!!")
        input("det var boten nap... och du förlorade dit fiske spö")
        spö_bg == False
        fråga_land1()

    else:
        input("du har ingen fiske spö att fiska med!")
        print("\033c", end="")
        fråga_land1()


    



def plundra():
    print("\033c", end="")
    blunder = input("vill du ta från ett (vuxen) eller ett (barn) eller skriv (baka) om du vill gå till baka")

    if blunder == "vuxen":
        print("du ska råna någon nu!")

        print("vad vill du använda?")

    while True:

        print("din tur! vad vill du använda?")
        vap_val = input("vill du använda (händer), (svärd) eller (flintlock) ")
        
        


        
            











def enemy():
    print("hej!!")

    


    























while loop == True:
    #-----------------------------------------------------------------------
    fråga11 = True
    print("\033c", end="")
    namn = input("Vad vill du heta: ")

    while fråga11 == True:
        age = läs_int ("hur gammal vill du vara: ")
        if age < 14 or age > 100:
            print("(du måste vara melan 14 och 100)")

    
    
        else:
            print("\033c", end="")
            print("du är en pirat i 1760 talet och du behöver göra pengar!")
            print("du ägger inget förutom 1000 pengar")
            fråga11 = False
            loop = False
            fråga_land1()
    #-----------------------------------------------------------------------

fråga_land1()




    

