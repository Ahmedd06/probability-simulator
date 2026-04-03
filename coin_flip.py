from random import randint 
import numpy as np
import random

colors =['blue', 'green','orange']



def coin_flip(n:int):
    tabmoy=[]
    s=0
    tab=[]
    for i in range(n):
        flip=np.random.randint(0,2)
        tab.append(flip)
    tab=np.array(tab)    
    tabmoy=np.cumsum(tab)/ np.arange(1,n+1)
    return tab,tabmoy
        
tab , tabmoy =coin_flip(1000)
print(tabmoy)
        
import matplotlib.pyplot as plt




for j in range(5):
    tab , tabmoy= coin_flip(1000)
    plt.plot(tabmoy, color= random.choice(colors))
    
plt.axhline(y=0.5, color='red', linestyle='--')
plt.savefig("graph.png")
plt.xlabel("nb de lancers")
plt.ylabel("moyenne")
plt.title("loi des grandes nombres ")
plt.savefig("graph.png")
plt.show()







    
            

    

