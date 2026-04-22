def get_data_and_calculate_fan_counts(team_fan_counts):
    count= "y"
    while count=="y":
        team_name=input("Which team do you support: ")

        #if team_name in team_fan_counts:
            #team_fan_counts[team_name]+=1
        #else:
          #  team_fan_counts[team_name]=1
        #al#ternative
        try:
            team_fan_counts[team_name]+=1
        except KeyError:
            team_fan_counts[team_name]=1
        
        count=input("Is there another person?")
def display_fan_counts(team_fan_counts):
    for team_name in team_fan_counts:
        print(team_name.team_fan_counts[team_name])

def main():
    team_fan_counts={}
    get_data_and_calculate_fan_counts(team_fan_counts)
    display_fan_counts(team_fan_counts)

main()