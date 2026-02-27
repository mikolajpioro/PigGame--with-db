import sqlite3
from sqlite3 import Error
import random

def establish_link():
    db_link = None
    try:
        db_link = sqlite3.connect("score_database.db")
        print("Connected to an SQLite databse")
        return db_link
    except Error as error:
        print(error)
    
    return db_link

def create_database(db_link):
    try:
        query = '''CREATE TABLE IF NOT EXISTS highscores(
                    id INTEGER PRIMARY KEY,
                    score INTEGER,
                    player STRING NOT NULL);'''
        executor = db_link.cursor()
        executor.execute(query)
        print("Table created")
    except Error as error:
        print(error)

def insert_data(db_link, score, player):
    try:
        query = '''INSERT INTO highscores
                    (score,player)
                    VALUES (?,?)'''
        executor = db_link.cursor()
        executor.execute(query, (score, player))
        db_link.commit()
    except Error as error:
        print(error)


def roll_dice():
    return random.randint(1,6)

def main():
    conn = establish_link()
    if conn is not None:
        create_database(conn)
    
    score = 0
    is_running = True

    print("***************")
    print("Welcome to the pig game :)")
    print("***************")

    while is_running:

        choice = input("Would you like to roll the dice or quit and save your score? (y/q): \n")

        if len(choice) != 1 or not choice.isalpha():
            print("Wrong input")
            continue

        elif choice.lower() == "y":
            points = roll_dice()
            if points == 1:
                print("You've rolled a one")
                print("Your points reset and you lose :()")
                score = 0
                is_running = False
            else:
                print(f"You roll a {points}")
                score += points
                print(f"Current score: {score}\n")
        
        elif choice.lower() == "q":
            player = input("Would you like to enter your name in order to save your score? (y/q): ")
            if player == "q":
                print("Okay bye :)")
                is_running = False
            else:
                insert_data(conn, score, player)
                print("Your score has been saved")
                is_running = False
        
        else:
            print("Wrong input")
            continue
            

    



if __name__ == "__main__":
    main()