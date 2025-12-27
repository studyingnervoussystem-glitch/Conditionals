name = input("What's your name?: ")

match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")

''' can do
case "Hermione":
        print("Gryffindor")
    case "Ron":
        print("Gryffindor")'''