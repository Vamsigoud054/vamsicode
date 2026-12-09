digital = []

def get_digi():

    if len(digital) == 0:
        return "No staff in Digital Zone"
    return digital

def add_digital():

    name = input("Enter Employee name: ")
    age = int(input("Enter your age: "))
    exp = input("Enter youe Experience level: ")
    location = input("Enter your Location: ")

    data = {"name":name,"age":age,"exp":exp,"location":location}

    digital.append(data)
    return f"Digital {name} added Succesfully"
