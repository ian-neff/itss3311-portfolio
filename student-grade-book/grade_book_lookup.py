# FILE HEADER
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Ian Neff
# Date: 09/21/2026
# Description: This program stores a gradebook with students names and grades. It allows the user to look up a student by name and see their grades, average, highest grade, scores abouve averge, and the scores in order from highest to lowest. If the student is not in the gradebook, the user is allowed to add the student and their scores into the gradebook and see the same information as the other students.
Gradebook = {
    "Mike": [90, 86, 75],
    "Kara": [100, 94, 89],
    "Darius":[94, 91, 83]
}
name= input("Please enter a name to look up: ")
if name in Gradebook:
    print(f"{name}: {Gradebook[name]}")
    print(f"Average: {sum(Gradebook[name])/len(Gradebook[name]):.2f}")
    print(f"Highest Grade: {max(Gradebook[name])}")
    Scores_above_average = 0
    for score in Gradebook[name]:
        if score > (sum(Gradebook[name])/len(Gradebook[name])):
            Scores_above_average += 1
    print(f"Scores above average: {Scores_above_average}")
    print(f"Sorted highest to lowest: {sorted(Gradebook[name], reverse=True)}")
else:
# After this else statement, the user is asked if they want to add the student they attempted to lookup to the gradebook. if they say yes they add the student's grades and then the program prints the same information they tried to lookup previously. If they say no, the program ends.
    print(f"{name} not found in the gradebook, would you like to add this person? (Y/N) ")
    choice = input().upper()

    if choice == "Y":
        grades = input("Please enter their grades separated by commas: ")
        Gradebook[name] = list(map(int, grades.split(",")))
        print(f"{name} has been added to the gradebook.")
        print(f"{name}: {Gradebook[name]}")
        print(f"Average: {sum(Gradebook[name])/len(Gradebook[name]):.2f}")
        print(f"Highest Grade: {max(Gradebook[name])}")
        Scores_above_average = 0
        for score in Gradebook[name]:
            if score > (sum(Gradebook[name])/len(Gradebook[name])):
                Scores_above_average += 1
        print(f"Scores above average: {Scores_above_average}")
        print(f"Sorted highest to lowest: {sorted(Gradebook[name], reverse=True)}")
    elif choice == "N":
        print(" Have a nice day!")