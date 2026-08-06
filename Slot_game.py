import random

def print_row(row):
    print("Spinning... \n")
    print('**********************')
    print(" | ".join(row))
    print('**********************')

def spin_row():
    symbols = ['🍒', '🥭', '🍉', '🔔', '⭐']
    return [ random.choice(symbols) for _ in range(3) ]
def get_payout(row, amount) :
    if row[0] == row[1] == row[2] :
        if row[0] == "🍒":
            return amount*3
        elif row[0] == "🥭":  
            return amount*4
        elif  row[0] == "🍉":
            return amount *5
        elif row[0] == "🔔":
            return amount*10
        elif row[0] == "⭐":
            return amount*20
    else:
        return 0

def main ():
    balance = 1000
    print("Python Slots Game")
    print("*****************")
    print("Symbols: 🍒  🥭  🍉  ⭐  🔔")

    while(balance > 0):
        print(f"Your balance is ${balance}")
        amount = input("Place an amount to bet: ")
        
        
        if not amount.isdigit() :
            print("Bet should be a full number")
            continue
        amount = int(amount)
        if amount <= 0 :
            print("Bet should be greater than zero")
            continue
        if amount > balance :
             print("Insufficient funds")
             continue
        balance -= amount
        
        row = spin_row()
        print_row(row)

        payout = get_payout(row, amount)
        if payout > 0 :
            print("CONGRATULATIONS! . you WON")
        else :
            print("sorry You lost")
        balance += payout
if __name__ == "__main__":
    main()