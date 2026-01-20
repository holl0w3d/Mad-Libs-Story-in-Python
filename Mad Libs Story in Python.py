print("Your Story:")

while True:
    noun = input("Noun: ").strip()
    verb = input("Verb: ").strip()
    adjective = input("Adjective: ").strip()
    place = input("Place: ").strip().title()

    print(f"\nThe {adjective} {noun} will {verb} to {place}!")

    again = input("\nPlay again? (y/n): ").lower()
    if again != "y":
        print("Thanks for playing!")
        break
