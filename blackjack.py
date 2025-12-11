#SIMPLE BLACKJACK GAME
import random
from ASCIIART import *
print(logo)
print( """
BLACKJACK RULES:
1. Card Values: 2-10 are face value. J, Q, K are 10. Ace (A) is 11 or 1.
2. Goal: Get a hand total closer to 21 than the dealer, without exceeding 21 (Bust).
3. Initial Deal: Both player and dealer receive two cards. Dealer shows one card (Upcard).
4. Player Turn: Player chooses to 'Hit' (take another card) or 'Stand' (keep current total).
5. Bust: If a hand exceeds 21, that hand immediately loses.
6. Ace Rule: If the hand total is over 21, any Ace is automatically converted from 11 to 1 to try and avoid a bust.
7. Dealer Turn: Dealer reveals the hidden card. Dealer must 'Hit' on any total less than 17 and must 'Stand' on 17 or greater.
8. Blackjack: An initial hand totaling 21 (Ace + 10-value card) is Blackjack and usually pays 3:2.
9. Winning: The highest score that does not exceed 21 wins. A tie is a 'Push' (bet returned).
""")
STANDARD_DECK = [
    # SPADES (♠)
    ('A', '♠'), ('2', '♠'), ('3', '♠'), ('4', '♠'), ('5', '♠'), ('6', '♠'), 
    ('7', '♠'), ('8', '♠'), ('9', '♠'), ('10', '♠'), ('J', '♠'), ('Q', '♠'), 
    ('K', '♠'),
    
    # HEARTS (♥)
    ('A', '♥'), ('2', '♥'), ('3', '♥'), ('4', '♥'), ('5', '♥'), ('6', '♥'), 
    ('7', '♥'), ('8', '♥'), ('9', '♥'), ('10', '♥'), ('J', '♥'), ('Q', '♥'), 
    ('K', '♥'),
    
    # DIAMONDS (♦)
    ('A', '♦'), ('2', '♦'), ('3', '♦'), ('4', '♦'), ('5', '♦'), ('6', '♦'), 
    ('7', '♦'), ('8', '♦'), ('9', '♦'), ('10', '♦'), ('J', '♦'), ('Q', '♦'), 
    ('K', '♦'),
    
    # CLUBS (♣)
    ('A', '♣'), ('2', '♣'), ('3', '♣'), ('4', '♣'), ('5', '♣'), ('6', '♣'), 
    ('7', '♣'), ('8', '♣'), ('9', '♣'), ('10', '♣'), ('J', '♣'), ('Q', '♣'), 
    ('K', '♣'),
]
def total_value(user_cards):
    user_value=0
    aces=0
    for i in user_cards:
        if(i[0]=='A'):
            user_value+=11
            aces+=1
        elif(i[0] in ['K','Q','J']):
            user_value+=10
        else:
            user_value+=int(i[0])
    while(user_value>21 and aces>0):
        user_value-=10
        aces-=1
    return user_value
def compare(user_score,bot_score):
    if(user_score==21 and bot_score!=21):
        print(win)
        return 1
    elif(user_score>21):
        print(lose)
        return -1
    elif(bot_score>21):
        print(win)
        return 1
    elif(user_score>bot_score):
        print(win)
        return 1
    
    elif(user_score<bot_score):
        print(lose)
        return -1
    else:
        print(draw)
        return 0
def deal_deck(game_deck):
    if len(game_deck)>0:
        return game_deck.pop()
    else:
        return None

total_wins=0
while(True):
    play=input("Do you want to play blackjack game?(y/n):")
    if(play.lower().strip()!="y"):
        break
    game_deck=STANDARD_DECK.copy()
    random.shuffle(game_deck)
    print("Dealing Cards...")
    user_cards=[]
    bot_cards=[]
    game_over=False
    for i in range(2):
        user_cards.append(deal_deck(game_deck))
        bot_cards.append(deal_deck(game_deck))
    print(f"Your cards are:{user_cards}")
    print(f"bot's first card is:{bot_cards[0]}")
    while(not game_over):
        hit_or_stand=input("Do you want to hit or stand(h/s)??")
        if(hit_or_stand.lower().strip()=="h"):
            user_cards.append(deal_deck(game_deck))
            print("your cards:",user_cards)
            if(total_value(user_cards)>21):
                compare(total_value(user_cards),total_value(bot_cards))
                game_over=True
        else:
            break
    if not game_over:
        print(f"bot's second card is:{bot_cards[1]}")
        print("User cards value",total_value(user_cards))
        while(total_value(bot_cards)<17):
            print("Since bot's card value less than 17 bot hits:")
            bot_cards.append(deal_deck(game_deck))
            
        print("Bot's card value",total_value(bot_cards))
        print("User cards value:",total_value(user_cards))

        result=compare(total_value(user_cards),total_value(bot_cards))
        if result==1:
            total_wins+=1 
    current_score=total_wins
    print(current_score)
print(thanks_art)





