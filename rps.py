import random

our_choices=["Rock", "Paper", "Scissor"]


print("Rock,Paper or Scissor")
our_choice= str(input("You Chose: "))


def ai():
    a=random.choice(our_choices)
    return a

ai_choice=ai()
print("Ai Chose:" ,ai_choice)

if ai_choice==our_choice:
    print("Its a Tie")
elif ai_choice=="Rock" and our_choice=="Paper":
    print("You Win!")
elif ai_choice=="Rock" and our_choice=="Scissor":
    print("You Lost :<")
elif ai_choice=="Paper" and our_choice=="Rock":
    print("You Lose :<")
elif ai_choice=="Paper" and our_choice=="Scissor":
    print("You Win!")
elif ai_choice=="Scissor" and our_choice=="Rock":
    print("You Win!")
elif ai_choice=="Scissor" and our_choice=="Paper":
    print("You Lost :<")
