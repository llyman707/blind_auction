blind_auction = {}

def users(name, bid):
    blind_auction[name] = bid
    print(blind_auction)

should_continue = True

while should_continue == True:
    print('welcome to the blind auction!')
    name = input("What is your name?: ")
    bid = input("What's your bid?: ")

    users(name, bid)

    bidding = input('Are there any other uses who want to bid? "yes" or "no": ').lower()

    if bidding == "no":
        winner = max(blind_auction, key=blind_auction.get)
        print(f"{winner} is the winner of this auction!")
        should_continue = False