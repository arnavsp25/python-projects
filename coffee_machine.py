mac=r'''
                          (
                          )     (
                   ___...(-------)-....___
               .-""       )    (          ""-.
         .-'``'|-._             )         _.-|
        /  .--.|   `""---...........---""`   |
       /  /    |                             |
       |  |    |                             |
        \  \   |                             |
         `\ `\ |                             |
           `\ `|                             |
           _/ /\                             /
          (__/  \                           /
       _..---""` \                         /`""---.._
    .-'           \                       /          '-.
   :               `-.__             __.-'              :
   :                  ) ""---...---"" (                 :
    '._               `"--...___...--"`              _.'
      \""--..__                              __..--""/
       '._     """----.....______.....----"""     _.'
          `""--..,,_____            _____,,..--""`
                        `"""----"""`
                        '''
data=[
    {
        "name":"espresso",
        "price":10,
        "water":50,
        "coffee":18,
        "milk":0,
    },
    {
        "name":"latte",
        "price":20,
        "water":200,
        "coffee":24,
        "milk":150,
    },
    {
        "name":"cappuccino",
        "price":30,
        "water":250,
        "coffee":24,
        "milk":100,
    }
]
r_p={
    "milk":200,
    "water":300,
    "coffee":66,
}
money=0
t=True
print(mac)
while t is True:
    choice=input("what would you like??(espresso/latte/cappucino) ")
    if(choice=="espresso"):
        for key,value in r_p.items():
            if value<data[0][key]:
                print("Not enough material")
                break
        else:
            p_given=int(input("insert money: $"))
            if(p_given < 10):
                print("sorry not enough money!!")
            else:
                r_p["water"]-=data[0]["water"]
                r_p["milk"]-=data[0]["milk"]
                r_p["coffee"]-=data[0]["coffee"]
                money+=10
                print("Here is ur espresso")
                print("change: ",p_given-10)
    elif(choice=="latte"):
        for key,value in r_p.items():
            if value<data[1][key]:
                print("Not enough material")
                break
        else:
            p_given=int(input("insert money: $"))
            if(p_given < 20):
                print("sorry not enough money!!")
            else:
                r_p["water"]-=data[1]["water"]
                r_p["milk"]-=data[1]["milk"]
                r_p["coffee"]-=data[1]["coffee"]
                money+=20
                print("Here is ur latte")
                print("change: ",p_given-20)
    elif(choice=="cappucino"):
        for key,value in r_p.items():
            if value<data[2][key]:
                print("Not enough material")
                break
        else:
            p_given=int(input("insert money: $"))
            if(p_given < 30):
                print("sorry not enough money!!")
            else:
                r_p["water"]-=data[2]["water"]
                r_p["milk"]-=data[2]["milk"]
                r_p["coffee"]-=data[2]["coffee"]
                money+=30
                print("Here is ur cappucino")
                print("change: ",p_given-30)
    elif(choice=="report"):
        for key,value in r_p.items():
            print(key,":",value)
        print("balance: ",money)
    else:
        print("wrong choice....try againn!!!")
