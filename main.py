from js import document

clubs = {
    "vball": {
        "Name": "Volleyball Varsity",
        "Description": "Improve your Volleyball skills and compete with different schools.",
        "Meeting Time": "Wednesdays 3:00-4:00 PM",
        "Location": "Quadrangle",
        "Club Moderator": "Mr Adrian Ruiz",
        "Number of Members": 20
    },
    "sci": {
        "Name": "Science Club",
        "Description": "Explores experiments and research projects.",
        "Meeting Time": "Tue and Thurs 3:00-4:00 PM",
        "Location": "Room 404",
        "Club Moderator": "Ms. Jameelyn Maramag",
        "Number of Members": 18
    },
    "glee": {
        "Name": "Glee Club",
        "Description": "Singing practices and performances.",
        "Meeting Time": "Mondays 3:00-5:00 PM",
        "Location": "High School Music Room",
        "Club Moderator": "Mr. Denver Martin",
        "Number of Members": 30
    },
    "math": {
        "Name": "Math Club",
        "Description": "Solves challenging problems and prepares for competitions.",
        "Meeting Time": "Mondays 2:30-3:30 PM",
        "Location": "Room 404",
        "Club Moderator": "Mr. Nicole Gabuya",
        "Number of Members": 18
    },
    "dance": {
        "Name": "Dance Club",
        "Description": "Focuses on choreography and performances.",
        "Meeting Time": "Tuesdays 3:00-5:00 PM",
        "Location": "Teatro Preciosa",
        "Club Moderator": "Mr. Alfred Cases",
        "Number of Members": 25
    }
}

def club_summary(club_key):
    club = clubs[club_key]
    return (
        f"{club['Name']}\n"
        f"Description: {club['Description']}\n"
        f"Meeting Time: {club['Meeting Time']}\n"
        f"Location: {club['Location']}\n"
        f"Moderator: {club['Club Moderator']}\n"
        f"Members: {club['Number of Members']:0f}"
    )

clubs = {
    "vball": {
        "Name": "Volleyball Varsity",
        "Description": "Improve your Volleyball skills and compete with different schools.",
        "Meeting Time": "Wednesdays 3:00-4:00 PM",
        "Location": "Quadrangle",
        "Club Moderator": "Mr Adrian Ruiz",
        "Number of Members": 20
    },
    "sci": {
        "Name": "Science Club",
        "Description": "Explores experiments and research projects.",
        "Meeting Time": "Tue and Thurs 3:00-4:00 PM",
        "Location": "Room 404",
        "Club Moderator": "Ms. Jameelyn Maramag",
        "Number of Members": 18
    },
    "glee": {
        "Name": "Glee Club",
        "Description": "Singing practices and performances.",
        "Meeting Time": "Mondays 3:00-5:00 PM",
        "Location": "High School Music Room",
        "Club Moderator": "Mr. Denver Martin",
        "Number of Members": 30
    },
    "math": {
        "Name": "Math Club",
        "Description": "Solves challenging problems and prepares for competitions.",
        "Meeting Time": "Mondays 2:30-3:30 PM",
        "Location": "Room 404",
        "Club Moderator": "Mr. Nicole Gabuya",
        "Number of Members": 18
    },
    "dance": {
        "Name": "Dance Club",
        "Description": "Focuses on choreography and performances.",
        "Meeting Time": "Tuesdays 3:00-5:00 PM",
        "Location": "Teatro Preciosa",
        "Club Moderator": "Mr. Alfred Cases",
        "Number of Members": 25
    }
}

def club_summary(club_key):
    club = clubs[club_key]
    return (
        f"{club['Name']}\n"
        f"Description: {club['Description']}\n"
        f"Meeting Time: {club['Meeting Time']}\n"
        f"Location: {club['Location']}\n"
        f"Moderator: {club['Club Moderator']}\n"
        f"Members: {club['Number of Members']:.0f}"
    )


def show_info(event):
    key = document.getElementById("club").value
    document.getElementById("summary").innerText = club_summary(key)

document.getElementById("button").addEventListener("click", (show_info))


