import time
abc = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L']
m=4
n=4
stanja=[]
polja = [' '] * m * n
racunar = False


def postaviRacunar(rac):
  global racunar
  racunar = rac



def postaviDimenzije(dimM, dimN):
  global m
  m = dimM
  global n
  n = dimN
  global polja
  polja = [' '] * m * n


def VratiMogucaStanja(horizontalno, stanje):
  svaStanja = []
  counter1 = 0
  while counter1 < m:
    counter2=0
    while counter2 < n:
      novoStanje = stanje.copy()
      if ValidanPotez(counter1*n + counter2 ,horizontalno, True, novoStanje)==True:
        svaStanja.append(novoStanje)
      counter2+=1
    counter1+=1
  return svaStanja  


def VratiMogucePoteze(horizontalno, stanje):
  potezi = []
  counter1 = 0
  while counter1 < m:
    counter2=0
    while counter2 < n:
      novoStanje = stanje.copy()
      if ValidanPotez(counter1*n + counter2 ,horizontalno, True, novoStanje)==True:
        potezi.append(counter1*n + counter2)
      counter2+=1
    counter1+=1
  return potezi    

def Kraj(horizontalno, stanje):
  isKraj=True
  counter1 = 0
  while counter1 < m:
    counter2=0
    while counter2 < n:
      if ValidanPotez(counter1*n + counter2 ,horizontalno, False, stanje)==True:
        isKraj=False
      counter2+=1
    counter1+=1

  return isKraj

  
def vratiIndeksPolja(imePolja):
  if imePolja==None:
    return -1

  indeksPolja=0
  counter = 0

  while counter < m:
    if imePolja[0] == str(counter+1):
      indeksPolja+=counter*n
      break
    counter+=1
    if counter==m:
      return -1
      
  counter = 0

  while counter < n:
    if imePolja[1] == abc[counter]:
      indeksPolja+=counter
      break
    counter+=1
    if counter==n:
      return -1  

  return indeksPolja    

def ValidanPotez(indeksPolja, horizontalno, odigraj, stanje):
  if horizontalno:
    if indeksPolja%n!=n-1 and stanje[indeksPolja]==' ' and stanje[indeksPolja+1]==' ':
      if odigraj:
        odigrajPotez(indeksPolja, indeksPolja+1, 'O', stanje)
      return True
    return False
  else:
    if indeksPolja>=0 and indeksPolja<len(stanje)-n and stanje[indeksPolja]==' ' and stanje[indeksPolja+n]==' ':
      if odigraj:
        odigrajPotez(indeksPolja, indeksPolja+n, 'X', stanje)
      return True
    return False

"""
def ValidanPotez_Ind(i, j, horizontalno, stanje):
  if i<0 or i>m-1 or j<0 or j>n-1:
      return False

  indeksPolja=i*n+j    
  if horizontalno:
    if indeksPolja%n!=n-1 and stanje[indeksPolja]==' ' and stanje[indeksPolja+1]==' ':
      return True
    return False
  else:
    if indeksPolja<m*n-n and stanje[indeksPolja]==' ' and stanje[indeksPolja+n]==' ':
      return True
    return False
"""

def PostaviNaPolje(indeksPolja, horizontalno, stanje):
  novoStanje = stanje.copy()

  if horizontalno:
    novoStanje[indeksPolja]='O'
    novoStanje[indeksPolja+1]='O'
    return novoStanje
  else:
    novoStanje[indeksPolja]='X'
    novoStanje[indeksPolja+n]='X'
    return novoStanje
  

def odigrajPotez(polje1, polje2, karakter, stanje):
    stanje[polje1]=karakter
    stanje[polje2]=karakter



def prikaz(stanje):
  gameOutput=''
  row = 0
  fieldRow = m - 1
  while row < m*2+4:
    if row==0 or row==m*2+3:  
      gameOutput+=" "
      column = 0
      while column < n:
          gameOutput+="   " +abc[column]
          column+=1
  

    if row>1 and row%2==0 and row<m*2+2:  
      gameOutput+= str(m + 1- int(row/2)) + ' '
      column = 0
      while column < n:
          gameOutput+= '| ' + stanje[fieldRow*n + column]+' '
          column+=1
      gameOutput+="| " + str(m + 1- int(row/2))
      fieldRow-=1

    if row%2==1 and row<m*2+2:  
      gameOutput+= "  "
      column = 0
      while column < n:
          gameOutput+='+---'
          column+=1
      gameOutput+='+'    

    if row!= m*2+1:
      gameOutput+='\n'
    row+=1

  print(gameOutput)


def max_value(stanje, horizontalno, dubina, alpha, beta, potez=None):
  if Kraj(horizontalno, stanje):
    return (potez, 100)
  lista_poteza = VratiMogucePoteze(horizontalno, stanje)
  if dubina == 0 or lista_poteza is None or len(lista_poteza) == 0:
   return (potez, heuristika(not horizontalno, stanje))
  else:
    for s in lista_poteza:
      alpha = max(alpha, min_value(PostaviNaPolje(s,horizontalno, stanje), not horizontalno, dubina - 1, alpha, beta, s if potez is None else potez), key=lambda x: x[1])
      if alpha[1] >= beta[1]:
        return beta
  return alpha


def min_value(stanje, horizontalno, dubina, alpha, beta, potez=None):
  if Kraj(horizontalno, stanje):
    return (potez, -100)
  lista_poteza = VratiMogucePoteze(horizontalno, stanje)
  if dubina == 0 or lista_poteza is None or len(lista_poteza) == 0:
    return (potez, heuristika(not horizontalno, stanje))
  else:
    for s in lista_poteza:
      beta = min(beta, max_value(PostaviNaPolje(s, horizontalno, stanje), not horizontalno, dubina - 1, alpha, beta, s if potez is None else potez), key=lambda x: x[1])
      if beta[1] <= alpha[1]:
        return alpha
  return beta

def minimax_alpha_beta(stanje, horizontalno, dubina, moj_potez, alpha=(None, -10), beta=(None, 10)):
  if moj_potez: 
    return max_value(stanje, horizontalno, dubina, alpha, beta)
  else:
    return min_value(stanje, horizontalno, dubina, alpha, beta)    
  

def heuristika(horizontalno, stanje):
    mojiPotezi = VratiBrojMogucihPoteza(horizontalno, stanje)
    protivnickiPotezi = VratiBrojMogucihPoteza(not horizontalno, stanje) 
    #print(str(mojiPotezi-protivnickiPotezi))
    #print(mojiPotezi)
    #print(protivnickiPotezi)
    #prikaz(stanje)
    return mojiPotezi - protivnickiPotezi  


def VratiBrojMogucihPoteza(horizontalno, stanje):
  count=0
  #count2=0
  counter1 = 0
  while counter1 < m:
    counter2=0
    while counter2 < n:
      if ValidanPotez(counter1*n + counter2 ,horizontalno, False, stanje)==True:
        count+=1
        #if zasticenoPolje(counter1, counter2, stanje, horizontalno):
          #count2+=1
      counter2+=1
    counter1+=1

  return count  

"""
def zasticenoPolje(i, j, stanje, horizontalno):
    if not horizontalno:   
      if ValidanPotez_Ind(i, j ,True, stanje)==False and ValidanPotez_Ind(i+1, j ,True, stanje)==False and ValidanPotez_Ind(i, j-1,True, stanje)==False and ValidanPotez_Ind(i+1, j-1 ,True, stanje)==False:
        print(i*n + j)
        return True
    else:
      if ValidanPotez_Ind(i, j ,False, stanje)==False and ValidanPotez_Ind(i, j+1 ,False, stanje)==False and ValidanPotez_Ind(i-1, j,False, stanje)==False and ValidanPotez_Ind(i-1, j+1 ,False, stanje)==False:
        return True
    return False    
"""

print("unesite dimenziju n:")
inputN = input()
print("unesite dimenziju m:")
inputM = input()
postaviDimenzije(int(inputN), int(inputM))
Horizontalno = False
stanja.append(polja)
trenutnoStanje= stanja[0].copy()
prikaz(trenutnoStanje) 

print("da li zelite da vi igrate prvi da/ne?")
racunarPostavljen=False

while racunarPostavljen==False:
  inputRedosled = input()
  if inputRedosled=="ne":
    postaviRacunar(1)
    racunarPostavljen=True
  if inputRedosled=="da":
    postaviRacunar(0)  
    racunarPostavljen=True
  if racunarPostavljen==False:
    print("unesite da ukoliko zelite da vi igrate prvi, i ne u koliko zelite da racunar igra prvi")  

while Kraj(Horizontalno, trenutnoStanje)==False:
  print("Neka igrac " + ("2" if Horizontalno else "1") + " unese potez:" )
  if int(Horizontalno)==racunar:
    inputPotez = -1
    while inputPotez==-1:
      inputPotez = vratiIndeksPolja(input())
      if inputPotez==-1:
        print("uneli ste nepostojece polje, molimo vas da unesete korektan naziv polja")
  else:
    print("racunar igra...")
    time.sleep(2)
    min_max_result = minimax_alpha_beta(trenutnoStanje, Horizontalno, 3, True)
    naj = min_max_result[0] if type(min_max_result) is tuple else (0,0) 
    inputPotez = naj  
    if inputPotez==None:
      inputPotez = VratiMogucePoteze(Horizontalno, trenutnoStanje)[0]
  
  if ValidanPotez(inputPotez, Horizontalno, True, trenutnoStanje): 
    Horizontalno= not Horizontalno
    print("trenutno stanje")
    prikaz(trenutnoStanje) 
  else:
    print("nevalidan potez, odigrajte ispravan potez")

if Horizontalno:
  print("Igrac 1 je pobedio")
else:
  print("Igrac 2 je pobedio") 


