ICount = 0
TCount = 0
IndividualList = []
TeamList = []
ValidGames = (
    "Table Tennis", "Badminton", "Long Jump", "100m Sprint", "Chess",
    "Scrabble", "Spelling Bee", "Speed Coding", "Jenga", "Mathletes",
    "Football", "Basketball"
)

def Main():
    print("\n----------------TOURNAMENT SCORING SYSTEM----------------")
    print("Welcome to the tournament system!")
    print("Menu:")
    print("1. Register for an event")
    print("2. Enter results")   
    print("3. View Individual Leaderboard")
    print("4. View Team Leaderboard")
    print("5. Save tournament data")
    print("6. Exit program")

    try:
        choice = int(input("Enter your choice (1-6): "))
        if choice == 1:
            EventType()
        elif choice == 2:
            EnterResults()
        elif choice == 3:
            IndividualLeaderboard()
        elif choice == 4:
            TeamLeaderboard()
        elif choice == 5:
            Save(prompt=True) 
        elif choice == 6:
            print("\nExiting program...")
            Save(prompt=True) 
            print("Thank you for using the Tournament Scoring System. Goodbye!")
            exit()
        else: 
            print("Invalid input. Please enter a number from the menu options (1-6).")
    except ValueError:
        print("Invalid input. Please enter a number.")

#---------------------
# ENTRY TYPE
# ---------------------
def EventType():
    print("\n--- EVENT REGISTRATION ---")
    print("Please select the type of event you want to participate in:")
    print("1. Individual")
    print("2. Team")

    try:
        choice = int(input("Enter your choice (1 or 2): "))
        if choice == 1: 
            RegisterIndividual() 
        elif choice == 2:
            RegisterTeam()
        else:
            print("Invalid input. Please enter 1 or 2.")
    except ValueError:
        print("Invalid input. Please enter a number.")
       

# ---------------------
# INDIVIDUAL REGISTRATION
# ---------------------
def RegisterIndividual():
    print("\n--- INDIVIDUAL REGISTRATION ---")
    global ICount
    if ICount < 20:
        while True:
            name = input("Enter your name: ")
            
            if not name.strip():
                print("Name cannot be blank. Please try again.")
                continue
                
            if any(c["Name"].lower() == name.lower() for c in IndividualList):
                print("This competitor is already registered! Please choose a different name.")
                continue
            break

        print(f"Individual name '{name}' accepted.")
        
        selected_games = Event()
        if not selected_games:
            print("Registration cancelled due to invalid game selection.")
            return

        IndividualList.append({
            "Name": name, 
            "Points": 0,
            "Games": selected_games
        })
        ICount += 1
        print(f"Individual {name} registered successfully for: {', '.join(selected_games)}!")
        
        Save(prompt=False)
    else:
        print("No more spaces available for individual registration.")

#--------------------
# NAME REGISTRATION
#--------------------
def Names():
    TeamMembers = []
    print("Enter the names of 5 team members:")
    while len(TeamMembers) < 5:
        try:
            member_name = input(f"Enter team member {len(TeamMembers) + 1} name: ")
            if member_name.strip():
                TeamMembers.append(member_name)
                print(f"Team member {member_name} registered successfully!")
            else:
                print("Name cannot be blank.")
        except KeyboardInterrupt:
            print("\nTotal Number of team members registered: ", len(TeamMembers))
            break
    return TeamMembers

#---------------------
# TEAM REGISTRATION 
#---------------------
def RegisterTeam():
    print("\n--- TEAM REGISTRATION ---")
    global TCount
    
    if TCount < 4:
        while True:
            team_name = input("Enter your team name: ")
          
            if not team_name.strip():
                print("Team name cannot be blank. Please try again.")
                continue  
                
            if any(c["Name"].lower() == team_name.lower() for c in TeamList):
                print("This team is already registered! Please choose a different name.")
                continue  
            break

        print(f"Team '{team_name}' name accepted.")
        members = Names() 
        
        selected_games = Event()
        if not selected_games:
            print("Registration cancelled due to invalid game selection.")
            return

        TeamList.append({
            "Name": team_name, 
            "Points": 0, 
            "Members": members,
            "Games": selected_games
        })
        TCount += 1
        print(f"You have registered the team {team_name} for: {', '.join(selected_games)} successfully!")
        
        Save(prompt=False)
            
    else:
        print("No more spaces available for team registration.")

#---------------------
# EVENT SELECTION
#---------------------
def Event():
    print("\n--- EVENT SELECTION ---")
    print("Select Event Mode:")
    print("1. Single")
    print("2. All events")

    try:
        event_choice = int(input("Enter your choice (1 or 2): "))
        if event_choice in [1, 2]:
            return Games(event_choice) 
        else:
            print("Invalid input. Please enter 1 or 2.")
            return []
    except ValueError:
        print("Invalid input. Please enter a number.")
        return []
       

#---------------------
# GAMES
#---------------------
def Games(event_choice):
    print("\n--- GAME SELECTION ---")
    if event_choice == 1:
        SingleGames = ValidGames[:10]
        print("Available Single Games:")
        for i, game in enumerate(SingleGames, start=1):
            print(f"{i}. {game}")
        while True:
            try:
                choice = int(input("Select a game by entering its number: "))
                if 1 <= choice <= len(SingleGames):
                    selected_game = SingleGames[choice - 1]
                    print(f"You have selected: {selected_game}")
                    return [selected_game] 
                print(f"Invalid choice. Please enter a number between 1 and {len(SingleGames)}.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    elif event_choice == 2:
        PickedGames = []
        print("Available All Events:")
        for i, event in enumerate(ValidGames, start=1):
            print(f"{i}. {event}")

        while len(PickedGames) < 5:
            try:
                choice = int(input("Select an event by entering its number: "))
                if 1 <= choice <= len(ValidGames):
                    selected_event = ValidGames[choice - 1]
                    if selected_event not in PickedGames:
                        PickedGames.append(selected_event)
                        print(f"You have selected: {selected_event} ({len(PickedGames)}/5)")
                    else:
                        print(f"You have already selected {selected_event}. Choose a different one.")
                else:
                    print(f"Invalid choice. Please enter a number between 1 and {len(ValidGames)}.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        return PickedGames 

#---------------------
# POINTS
#---------------------
def add_points(winner_name, points_to_add):
    for competitor in IndividualList:
        if competitor["Name"].lower() == winner_name.lower():
            competitor["Points"] += points_to_add
            return
            
    for team in TeamList:
        if team["Name"].lower() == winner_name.lower():
            team["Points"] += points_to_add
            return
            
    print(f"Warning: Winner '{winner_name}' not found in either individual or team registries!")

#---------------------
# ENTER RESULTS
#---------------------
def EnterResults():
    print("\n--- ENTER RESULTS ---")
    while True:
        event_name = input("Event name: ").strip()

        if any(game.lower() == event_name.lower() for game in ValidGames):
            break  
        else:
            print(f"'{event_name}' is not an official tournament event. Try again.")

    point_scale = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]
    positions = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th", "10th"]

    print("(Type 'done' at any point if there are no more winners to enter)")

    for i in range(10):
        winner = input(f"Enter {positions[i]} place winner name: ").strip()
        
        if winner.lower() == "done":
            print("Finished entering winners early.")
            break 
            
        if not winner:
            print("Position cannot be empty. Skipping position.")
            continue
            
        add_points(winner, point_scale[i])

    print(f"Results entered successfully for {event_name}!")
    Save(prompt=False)

#---------------------
# LEADERBOARDS
#---------------------
def IndividualLeaderboard():
    print("\n--- INDIVIDUAL LEADERBOARD ---")
    if not IndividualList:
        print("No individuals registered yet.")
        return

    IndividualList.sort(key=lambda competitor: competitor["Points"], reverse=True)
    for competitor in IndividualList:
        games_str = ", ".join(competitor["Games"])
        print(f"{competitor['Name']}: {competitor['Points']} points | Events: {games_str}")

def TeamLeaderboard():
    print("\n--- TEAM LEADERBOARD ---")
    if not TeamList:
        print("No teams registered yet.")
        return

    TeamList.sort(key=lambda team: team["Points"], reverse=True)
    for team in TeamList:
        games_str = ", ".join(team["Games"])
        print(f"{team['Name']}: {team['Points']} points | Events: {games_str}")

#---------------------
# SAVE TO FILE
#---------------------
def Save(prompt=True):
    execute_save = False
    
    if prompt:
        print("\nWould you like to save the current tournament data? (yes/no)")
        choice = input("Yes/No: ").lower()
        if choice in ["yes", "y"]:
            execute_save = True
        else:
            print("Tournament data not saved.")
    else:
        execute_save = True 

    if execute_save:
        with open("tournament_data.txt", "w") as file:
            # Write out all individual competitors
            file.write("--- INDIVIDUAL COMPETITORS ---\n")
            for competitor in IndividualList:
                games_list = ", ".join(competitor["Games"])
                file.write(f"{competitor['Name']}: {competitor['Points']} points | Events: {games_list}\n")
            
            file.write("\n") # Blank spacer line
            
            # Write out all team competitors
            file.write("--- TEAM COMPETITORS ---\n")
            for team in TeamList:
                games_list = ", ".join(team["Games"])
                members_list = ", ".join(team["Members"])
                file.write(f"{team['Name']}: {team['Points']} points | Members: [{members_list}] | Events: {games_list}\n")
                
        if prompt:
            print("Tournament data saved successfully into tournament_data.txt!")
        else:
            print("Saved!")

# --- PROGRAM RUNNER ---
if __name__ == "__main__":
    while True:
        Main()
