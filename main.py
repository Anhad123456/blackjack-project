import art
import random
print(art.logo)

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def deal_card(card_list):
    random_num = random.choice(cards)
    card_list.append(random_num)
    if 11 in card_list:
        if sum(card_list) > 21:
            ind = card_list.index(11)
            card_list[ind] = 1

def show_cards(player_cards, dealer_cards):
    print(f"you have {player_cards} = {sum(player_cards)}")
    print(f"dealer has {dealer_cards} = {sum(dealer_cards)}")

def blackjack():
    newGame = input("do you want to play a game of blackjack? y or n: ")
    if newGame == 'n':
        return
    dealer_cards = []

    player_cards = []
    deal_card(player_cards)
    deal_card(dealer_cards)
    deal_card(player_cards)

    show_cards(player_cards, dealer_cards)

    more_cards = True
    while more_cards:
        if sum(player_cards) >=21:
            more_cards = False
            break

        response = input("Do you want one more card, y or n: ")
        if response == "y":
            deal_card(player_cards)
            show_cards(player_cards, dealer_cards)
        else:
            more_cards = False

    while sum(dealer_cards) <= 16:
        deal_card(dealer_cards)

    player_sum = sum(player_cards)
    dealer_sum = sum(dealer_cards)

    if player_sum > 21:
        print(f"You have {player_sum}, dealer has {dealer_sum}, you bust!")

    elif dealer_sum > 21:
        print(f"You have {player_sum}, dealer has {dealer_sum}, dealer busts, you win!")

    elif player_sum > dealer_sum :
        print(f"You have {player_sum}, dealer has {dealer_sum}, you win!")

    elif player_sum < dealer_sum:
        print(f"You have {player_sum}, dealer has {dealer_sum}, you lose!")

    else:
        print(f"You have {player_sum}, dealer has {dealer_sum}, it's a draw!")

    blackjack()


blackjack()