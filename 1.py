contacts = {}
all_votes = []

while True:
    print("1. Add contact")
    print("2. Search contact")
    print("3. Show all contacts")
    print("4. Register vote")
    print("5. Analyze votes")
    print("0. Exit")

    choice = input("Choice: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")
        contacts.update({name: {"phone": phone, "email": email}})
        print("Added.")

    elif choice == "2":
        name = input("Name: ")
        info = contacts.get(name)
        if info:
            print(name, info["phone"], info["email"])
        else:
            print("Not found.")

    elif choice == "3":
        if contacts:
            for name, info in contacts.items():
                print(name, info["phone"], info["email"])
        else:
            print("Empty.")

    elif choice == "4":
        voter = input("Voter: ")
        vote = input("Vote: ")
        all_votes.append((voter, vote))
        print("Vote added.")

    elif choice == "5":
        if not all_votes:
            print("No votes.")
        else:
            counts = {}
            for voter, vote in all_votes:
                if vote in counts:
                    counts[vote] = counts[vote] + 1
                else:
                    counts[vote] = 1

            voters = set(v for v, _ in all_votes)
            candidates = set(c for _, c in all_votes)

            print("Total votes:", len(all_votes))
            print("Unique voters:", len(voters))
            print("Unique candidates:", len(candidates))

            max_vote = 0
            max_name = ""
            for name in counts:
                print(name, "->", counts[name], "votes")
                if counts[name] > max_vote:
                    max_vote = counts[name]
                    max_name = name

            print("Winner:", max_name, "with", max_vote, "votes")

    elif choice == "0":
        print("Bye.")
        break

    else:
        print("Invalid.")