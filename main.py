# working with strings - Student Profile Showcase
from pyscript import display, document


def generate_message(e):
    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value

    profile_message = f'''
🧑‍🎓 Student Profile
Name   : {name}
Age    : {age}
School : {school}

📝 Notes:
{name} is currently {age} years old and studies at {school}.
This information was gathered through input fields and displayed using
a multiline string in Python via PyScript.
    '''

    display(profile_message, target="output")

