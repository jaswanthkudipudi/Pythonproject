import json
import os

DATA_FILE = "ctcms_data.json"

# -------------------- Data Handling --------------------
def load_data():
    """Load data from JSON file or initialize empty structure."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            print("Warning: Data file corrupted. Starting fresh.")
    return {"courses": {}, "timetable": {}}

def save_data(data):
    """Save data to JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except IOError:
        print("Error: Could not save data.")

# -------------------- Course Management --------------------
def add_course(data):
    course_id = input("Enter Course ID: ").strip()
    if course_id in data["courses"]:
        print("Course ID already exists.")
        return
    name = input("Enter Course Name: ").strip()
    instructor = input("Enter Instructor Name: ").strip()
    credits = input("Enter Credits: ").strip()

    if not credits.isdigit():
        print("Credits must be a number.")
        return

    data["courses"][course_id] = {
        "name": name,
        "instructor": instructor,
        "credits": int(credits)
    }
    save_data(data)
    print("Course added successfully.")

def view_courses(data):
    if not data["courses"]:
        print("No courses available.")
        return
    print("\n--- Course List ---")
    for cid, details in data["courses"].items():
        print(f"{cid}: {details['name']} | Instructor: {details['instructor']} | Credits: {details['credits']}")

def update_course(data):
    course_id = input("Enter Course ID to update: ").strip()
    if course_id not in data["courses"]:
        print("Course not found.")
        return
    name = input("Enter new Course Name (leave blank to keep current): ").strip()
    instructor = input("Enter new Instructor Name (leave blank to keep current): ").strip()
    credits = input("Enter new Credits (leave blank to keep current): ").strip()

    if name:
        data["courses"][course_id]["name"] = name
    if instructor:
        data["courses"][course_id]["instructor"] = instructor
    if credits:
        if credits.isdigit():
            data["courses"][course_id]["credits"] = int(credits)
        else:
            print("Invalid credits. Keeping old value.")

    save_data(data)
    print("Course updated successfully.")

def delete_course(data):
    course_id = input("Enter Course ID to delete: ").strip()
    if course_id in data["courses"]:
        del data["courses"][course_id]
        # Remove from timetable if assigned
        for day in data["timetable"]:
            data["timetable"][day] = [c for c in data["timetable"][day] if c != course_id]
        save_data(data)
        print("Course deleted successfully.")
    else:
        print("Course not found.")

# -------------------- Timetable Management --------------------
def assign_course(data):
    if not data["courses"]:
        print("No courses available to assign.")
        return
    day = input("Enter Day (e.g., Monday): ").strip().capitalize()
    course_id = input("Enter Course ID to assign: ").strip()

    if course_id not in data["courses"]:
        print("Invalid Course ID.")
        return

    data["timetable"].setdefault(day, [])
    if course_id in data["timetable"][day]:
        print("Course already assigned to this day.")
        return

    data["timetable"][day].append(course_id)
    save_data(data)
    print("Course assigned to timetable.")

def view_timetable(data):
    if not data["timetable"]:
        print("No timetable entries.")
        return
    print("\n--- Timetable ---")
    for day, courses in data["timetable"].items():
        course_names = [data["courses"][cid]["name"] for cid in courses if cid in data["courses"]]
        print(f"{day}: {', '.join(course_names)}")

def remove_course_from_timetable(data):
    day = input("Enter Day: ").strip().capitalize()
    if day not in data["timetable"]:
        print("No courses assigned for this day.")
        return
    course_id = input("Enter Course ID to remove: ").strip()
    if course_id in data["timetable"][day]:
        data["timetable"][day].remove(course_id)
        save_data(data)
        print("Course removed from timetable.")
    else:
        print("Course not found in timetable for this day.")

# -------------------- Main Menu --------------------
def main():
    data = load_data()
    while True:
        print("\n===== Course Timetable & Management System =====")
        print("1. Add Course")
        print("2. View Courses")
        print("3. Update Course")
        print("4. Delete Course")
        print("5. Assign Course to Timetable")
        print("6. View Timetable")
        print("7. Remove Course from Timetable")
        print("0. Exit")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            add_course(data)
        elif choice == "2":
            view_courses(data)
        elif choice == "3":
            update_course(data)
        elif choice == "4":
            delete_course(data)
        elif choice == "5":
            assign_course(data)
        elif choice == "6":
            view_timetable(data)
        elif choice == "7":
            remove_course_from_timetable(data)
        elif choice == "0":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()