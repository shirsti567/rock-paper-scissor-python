# ROCK PAPER SCISORS GAME
x=input("ENTER YOUR FIST CHOICE (ROCK/PAPER/SCISSOR)?").upper()
y=input("ENTER YOUR SECOND CHOICE (ROCK/PAPER/SCISSOR)?").upper()
if x == "ROCK" and y =="PAPER":
    print("SECOND ONE WINS.")
elif x =="ROCK" and y == "SCISSOR" :
    print("FIRST ONE WINS.")
elif x =="PAPER" and y == "ROCK" :
    print("FIRST ONE WINS.")
elif x =="PAPER" and y == "SCISSOR" :
    print("SECOND ONE WINS.")
elif x =="SCISSOR" and y == "ROCK" :
    print("SECOND ONE WINS.")
elif x =="SCISSOR" and y == "PAPER" :
    print("FIRST ONE WINS.")
elif x == y:
    print("IT IS A TIE.")
else:
    print("INPUT IS INVALID")
