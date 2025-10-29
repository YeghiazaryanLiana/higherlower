from game_data import data
import random
def get_random_account():
    return random.choice(data)

def format_data(account):
 name=account["name"]
 description=account["description"]
 country=account["country"]
 return f'{name}:, {description},from {country}'

def check_answer(guess,a_flw,b_flw):
   if a_flw>b_flw:
      if guess=="a":
         return True
      else:
         return False
   else:
      if guess=="b":
         return True
      else:
         return False
         

def game():
   score=0
   game_cont=True
   account_1=get_random_account()
   account_2=get_random_account()
   while game_cont:
      
      account_1=account_2
      account_2=get_random_account()
      while account_1==account_2:
         account_2=get_random_account()
      print(f"compare a {format_data(account_1)}")
      print("VS")
      print(f"B:{format_data(account_2)}")

      guess=input("Ov uni aveli shat hetevord?(gri a kam b ) ").lower()
      account_1_count=account_1["follower_count"]
      account_2_count=account_2["follower_count"]
      answer=check_answer(guess, account_1_count, account_2_count)

      if answer:
         score+=1
         print(f"Yor score is {score}")
      else:
        game_cont=False
      print(f"Your final score is {score }")
         



game()
    
