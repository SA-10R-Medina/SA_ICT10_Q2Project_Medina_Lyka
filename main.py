from pyscript import display, document


def general_weighted_average(e):
    document.getElementById('student_info').innerHTML = ' '
    document.getElementById('summary').innerHTML = ' '
    document.getElementById('output').innerHTML = ' '
    subjects = ['Science', 'Math', 'English', 'Filipino', 'ICT', 'PE']
    units_subject = (5, 3, 2, 1)

    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value

    science = float(document.getElementById('science').value)
    math = float(document.getElementById('math').value)
    english = float(document.getElementById('english').value)
    filipino = float(document.getElementById('filipino').value)
    ict = float(document.getElementById('ict').value)
    pe = float(document.getElementById('pe').value)

    weighted_sum = (science * units_subject[0] + 
           math * units_subject[0] + 
           english * units_subject[0] + 
           filipino * units_subject[1] + 
           ict * units_subject[2] + 
           pe * units_subject[3]) 
    total_units = (units_subject[0] * 3) + units_subject[1] + units_subject[2] + units_subject[3]
    gwa = weighted_sum / total_units
    
    summary = f"""{subjects[0]}: {science:.0f}
{subjects[1]}: {math:.0f}
{subjects[2]}: {english:.0f}
{subjects[3]}: {filipino:.0f}
{subjects[4]}: {ict:.0f}
{subjects[5]}: {pe:.0f}
    """
    result = ":D" if gwa >= 75 else ":("
    display(f'Name: {first_name} {last_name}', target="student_info")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f} {result}', target='output')


#This part is for the club but I'm sorry maam I really can't get it to show up. I've asked friends and ai)
clubs = {

    "Sports Club": {
        "Name of the club": "Sports Club",
        "Description": "A club for students who seek to push their physical limits.",
        "Meeting time": "Monday 2:00 - 4:00",
        "Location": "Gym",
        "Club Moderator": "Sir Mariano",
        "Number of members": "6"
    },

    "Science Club": {
        "Name of the club": "Science Club",
        "Description": "For students with a love for the study of the natural world.",
        "Meeting time": "Tuesday 1:30 - 4:00",
        "Location": "Labratory",
        "Club Moderator": "Sir Lucena",
        "Number of members": "7"
    },

    "Math Club": {
        "Name of the club": "Mathletes",
        "Description": "For students with a gift for the calculations.",
        "Meeting time": "Wednesday 3:00 - 5:00",
        "Location": "Room 214",
        "Club Moderator": "Miss Lim",
        "Number of members": "6"
    },

    "Music Club": {
        "Name of the club": "Glee Club",
        "Description": "A club where students may learn how to use their voice.",
        "Meeting time": "Thursday 2:30 4:30",
        "Location": "Music Room",
        "Club Moderator": "Miss Llianes",
        "Number of members": "7"
    }

}

def display_club_info(club_name):
    if club_name in clubs:
        print("\n" + club_name)
        print("-" * 25)
        for key, value in clubs[club_name].items():
            print(f"{key}: {value}")
    else:
        print("Club not found.")

for club in clubs:
    display_club_info(club)
