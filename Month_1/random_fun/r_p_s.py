import random

def main() :
    l1 = ["rock","papper","sissor"]
    user_score = 0
    comp_score = 0
    for i in range (1,4):
        user_input = input("Choose => (Rock, Papper, sissor): ")
        comp_input = random.choice(l1)
        print(comp_input)
        user_score, comp_score = (scoreBoard(user_input,comp_input,user_score,comp_score))
    print(user_score, comp_score)
    print(winner(user_score,comp_score))


def scoreBoard(u_i,c_i,u_s,c_s) :
    if u_i.lower() == c_i.lower():
        print("Oh same! \n lets play again!")
        return u_s,c_s
    elif( u_i.lower() == "rock") & (c_i.lower() == "sissor"):
        print("User wins \n gains a point")
        return u_s + 1,c_s
    elif (u_i.lower() == "sissor") & (c_i.lower() == "rock"):
        print("Computer wins \n gains a point")
        return c_s + 1,u_s
    elif (u_i.lower() == "papper") & (c_i.lower() == "rock"):
        print("User wins \n gains a point")
        return u_s + 1,c_s
    elif (u_i.lower() == "rock") & (c_i.lower() == "papper"):
        print("Computer wins \n gains a point")
        return c_s + 1,u_s
    elif (u_i.lower() == "sissor") & (c_i.lower() == "papper"):
            print("User wins \n gains a point")
            return u_s + 1,c_s
    elif( u_i.lower() == "papper") & (c_i.lower() == "rock"):
        print("Computer wins \n gains a point")
        return c_s + 1,u_s
    else:
        return ("Give a valid input!")

def winner(u_s, c_s):
    if u_s > c_s:
        return (" Congratulation !!! \n You wins!!!!")
    elif u_s == c_s :
        return("retry")
    else:
        return ("You lost. \n Better luck next time!")

if __name__ == "__main__":
    main()