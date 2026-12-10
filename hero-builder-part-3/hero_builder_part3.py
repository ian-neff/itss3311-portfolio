# ITSS 3311 - Assignment 7: Hero Builder Part 3 -- Crash-Proof & Tested
# Student Name: Ian Neff
# Date: 11/3/2026

# Description: This is an add on to the hero builder prgram from A5 and A6. This program now adds a feature to check for crashes or damages to a save file. Using exeptions and assertions, the program will now check for errors. The program will also now print a battle report at the end of the game based off of the hero's level and rounds fought. With the hero's name, role, level, rounds fought, total damage, average damage per round, and if the hero leveled up from the battle.
# DEBUG Note: One real bug I ran into was that I had accidently put hero_builder.txt as the save file instead of hero_save.txt. This caused the program to not find the save file and create a new hero every time. After finding what the cause was, I fixed this by changing the save file name to hero_save.txt in the load_hero function.
import random
SAVE_FILE = "hero_save.txt"

def roll_damage(weapon, bonus=0):
    assert bonus >= 0, "Bonus can't be negative"
    return random.randint(1, 10) + bonus

def level_up(current_level, xp_earned=50):
    if xp_earned >= current_level * 100:
        return current_level + 1
    return current_level

def get_rounds():
    while True:
        try:
            rounds = int(input("rounds fought (0 if the hero fled): "))
            if rounds < 0:
                raise ValueError("Rounds must be at least 0.")
            return rounds
        except ValueError:
            print("Invalid rounds. Please enter a whole number, 0 or more.")
# In get_level, I used an exption to check if the user input is a valid level between 1 and 20. If the user inputs a number outside of this range, a ValueError is raised and the user is prompted to enter a valid level.
def get_level():
    while True:
        try:
            level = int(input("Enter a hero level from 1 to 20: "))
            if level < 1 or level > 20:
                raise ValueError ("Level must be from 1 to 20.")
            return level
        except ValueError:
            print("Invalid level. Please enter a whole number from 1 to 20.")
# Here I use an assertion to check if the total damage is negative, which as it should not be, if it is negative, the program will raise an assertion error.
def average_damage(total, rounds):
    assert total >= 0, "Total damage can't be negative"
    try:
        return total / rounds
    except ZeroDivisionError:
        return 0

def load_hero(filename):
    hero = None
    try:
        with open(filename, "r") as f:
            line = f.read().strip()
            name, role, hero_id, email = line.split(",")
    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")
    except ValueError:
        print("Save file is damaged. Using a guest hero.")
    else:
        hero = {"name": name, "role": role, "id": hero_id, "email": email}
    finally:
        print("Guild records check complete.")
    return hero

def run_battle(weapon, bonus, rounds):
    total = 0
    for i in range(rounds):
        damage = roll_damage(weapon, bonus)
        total += damage
        print(f"Round {i+1}: {weapon} deals {damage - bonus} + {bonus} bonus = {damage} damage!")
    return total
def print_report(hero, level, rounds, total, average, new_level):
    print()
    print("===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")
    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")

# Plain assert tests. No input() allowed in a test!
def test_average_normal():
    assert average_damage(30, 3) == 10
def test_average_zero_rounds():
    assert average_damage(25, 0) == 0
def test_average_negative_total():
# To prove an error happens: call it inside try, set a flag
# in the except, then assert on the flag AFTER the try/except.
    raised = False
    try:
        average_damage(-5, 2)
    except AssertionError:
        raised = True
    assert raised, "Negative total should have raised AssertionError"
def test_level_up():
    assert level_up(1, 100) == 2
    assert level_up(1, 50) == 1
def run_tests():
    test_average_normal()
    test_average_zero_rounds()
    test_average_negative_total()
    test_level_up()
    print("All tests passed!")

def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")
    hero = load_hero("hero_save.txt")
    if hero is None:
        hero = {"name": "Guest", "role": "Warrior"}
    level = get_level()
    rounds = get_rounds()
    bonus = level // 5
    total = run_battle("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level, total * 10)
    print_report(hero, level, rounds, total, average, new_level)
main()