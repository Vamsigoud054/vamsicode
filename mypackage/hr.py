human = []

def get_hr():

    if len(human) == 0:
        return "No Staff in Hr zone"
    return human

def add_hr():

    name = input("Enter name: ")
    age  = int(input("Enter age: "))
    exp = int(input("Enter Experience: "))
    gender = input("Enter your gender: ")

    hrr = {"name":name,"age":age,"exp":exp,"gender":gender}
    human.append(hrr)

    return f"Hr {name} added Succesfuly"