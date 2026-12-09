tech = []

def get_tech():

    if len(tech) == 0:
        return "No Staff in Tech Zone"
    return tech

def add_tech():

    name = input("Enter name: ")
    skill = input("Enter Skill: ")
    gender = input("Enter gender: ")
    exp = int(input("Enter your Experience: "))


    data = {"name":name,"skill":skill,"gender":gender,"exp":exp}
    tech.append(data)
    return f" {name} added to Tech Zone Succesfully"