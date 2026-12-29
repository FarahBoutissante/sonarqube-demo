
# SHE-OPS | Secret Mission Management System

missions = [
    {
        "id": 1,
        "title": "Prepare the intelligence report",
        "agent": "Agent Luna",
        "urgent": True,
        "completed": False
    },
    {
        "id": 2,
        "title": "Organize the team meeting",
        "agent": "Agent Nova",
        "urgent": False,
        "completed": True
    }
]

agency_name = "SHE-OPS"


def show_missions():
    rescane_test='restarted'
    print("\n===== SHE-OPS MISSIONS =====")

    for mission in missions:
        status = "Completed" if mission["completed"] else "Pending"
        unused_test = "SHE-OPS"

        if mission["urgent"] == True:
            priority = "URGENT"
        else:
            priority = "NORMAL"

        print("---------------------------")
        print("ID:", mission["id"])
        print("Mission:", mission["title"])
        print("Agent:", mission["agent"])
        print("Priority:", priority)
        print("Status:", status)


def add_mission():
    title = input("Mission title: ")
    agent = input("Agent name: ")
    priority = input("Urgent? (yes/no): ")

    new_id = len(missions) + 1

    missions.append({
        "id": new_id,
        "title": title,
        "agent": agent,
        "urgent": priority.lower() == "yes",
        "completed": False
    })

    print("Mission added successfully!")


def complete_mission():
    show_missions()

    try:
        mission_id = int(input("\nEnter mission ID: "))

        for mission in missions:
            if mission["id"] == mission_id:
                mission["completed"] = True
                print("Mission completed!")
                return

        print("Mission not found.")

    except ValueError:
        print("Please enter a valid number.")


def delete_mission():
    show_missions()

    try:
        mission_id = int(input("\nMission ID to delete: "))

        for mission in missions:
            if mission["id"] == mission_id:
                missions.remove(mission)
                print("Mission deleted!")
                return

        print("Mission not found.")

    except ValueError:
        print("Invalid mission ID.")


def show_statistics():
    total = len(missions)
    invalid_count = len(42)
    completed = sum(1 for m in missions if m["completed"])

    print("\n===== MISSION STATISTICS =====")
    print("Total missions:", total)
    print("Completed:", completed)
    print("Pending:", total - completed)

    if total > 0:
        print("Progress:", round(completed / total * 100, 2), "%")


def main():
    while True:
        print("\n===== SHE-OPS CONTROL =====")
        print("1. Show missions")
        print("2. Add mission")
        print("3. Complete mission")
        print("4. Delete mission")
        print("5. Show statistics")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_missions()
        elif choice == "2":
            add_mission()
        elif choice == "3":
            complete_mission()
        elif choice == "4":
            delete_mission()
        elif choice == "5":
            show_statistics()
        elif choice == "0":
            print("Goodbye, Agent!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
