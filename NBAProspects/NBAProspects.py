#NBAProspects


"""This program will write an NBA prospect Evaluater using nested if staments. It will 
evaluate a basketball player based on the player's position and statistics"""

print("Welcome to the NBA Draft Prospect Evaluator!")

position = input("Enter the player's position (guard, forward, or center): ")

if position == "guard":
    points = float(input("Enter points per game: "))
    assists = float(input("Enter assists per game: "))
    tpointPer = float(input("Enter three-point percentage: "))

    if points >= 18:
        if assists >= 6:
            if tpointPer >= 38:
                print("SCOUTING RESULT: LOTTERY PICK")
                
    if points >= 18:
        if assists >= 6:
            if tpointPer < 38:
                print("SCOUTING RESULT: FIRST-ROUND PROSPECT")
                
    if points >= 18:
        if assists < 6:
            print("SCOUTING RESULT: SCORING SPECIALIST")

    if points < 18:
        if assists >= 7:
             print("SCOUTING RESULT: PASS-FIRST PROSPECT")         
             
    if points < 18:
        if assists < 7:
            print("SCOUTING RESULT: NEEDS MORE DEVELOPMENT")
    
            
if position == "center":
    rebounds = float(input("Enter rebounds per game: "))
    blocks = float(input("Enter blocks per game: "))
    fieldGoal = float(input("Enter field-goal percentage: "))
    
    if rebounds >= 10:
        if blocks >= 2:
            if fieldGoal >= 55:
                print("SCOUTING RESULT: LOTTERY PICK")
                
    if rebounds >= 10:
        if blocks >= 2:
            if fieldGoal < 55:
                print("SCOUTING RESULT: FIRST-ROUND PROSPECT")
    
    if rebounds >= 10:
        if blocks < 2:
            print("SCOUTING RESULT: STRONG REBOUNDING PROSPECT")
            
    if rebounds < 10:
        if blocks >= 2.5:
            print("SCOUTING RESULT: DEFENSIVE SPECIALIST")
            
    if rebounds < 10:
        if blocks < 2.5:
            print("SCOUTING RESULT: NEEDS MORE DEVELOPMENT")
            

if position == "forward":
    pointsPer = float(input("Enter points per game: "))
    rebounds2 = float(input("Enter rebounds per game: "))
    fieldGoalPer = float(input("Enter field-goal percentage: "))
    
    if pointsPer >= 15:
        if rebounds2 >= 7:
            if fieldGoalPer >= 50:
                print("SCOUTING RESULT: LOTTERY PICK")

    if pointsPer >= 15:
        if rebounds2 >= 7:
            if fieldGoalPer < 50:
                print("SCOUTING RESULT: FIRST-ROUND PROSPECT")

    if pointsPer >= 15:
        if rebounds2 < 7:
            print("SCOUTING RESULT: OFFENSIVE SPECIALIST")

    if pointsPer < 15:
        if rebounds2 >= 9:
            print("SCOUTING RESULT: DEFENSIVE/REBOUNDING PROSPECT")
            
    if pointsPer < 15:
        if rebounds2 < 9:
            print("SCOUTING RESULT: NEEDS MORE DEVELOPMENT")
                
                
                
                