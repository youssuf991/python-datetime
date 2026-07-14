import datetime  # Allows us to work with dates

# Dictionary to store events
# Key = event name
# Value = event date
events = {}


# Function to add a new event
def add_event():

    # Ask the user to enter the event name
    event_name = input("Enter the event name: ")

    # Ask the user to enter the event date
    date_input = input("Enter the event date (YYYY-MM-DD): ")

    # Try converting the input string into a date
    try:
        event_date = datetime.datetime.strptime(date_input, "%Y-%m-%d").date()
    except ValueError:
        # If the date format is incorrect
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    # Save the event in the dictionary
    events[event_name] = event_date

    # Confirmation message
    print("Event successfully added!")


# Function used to help sort events by date
def get_event_date(item):
    # item looks like: ("Event Name", event_date)
    return item[1]  # Return only the date for sorting


# Function to display events
def list_events():

    # Check if the dictionary is empty
    if len(events) == 0:
        print("No upcoming events.")
        return

    print("\nUpcoming Events:")

    # Sort events by date
    sorted_events = sorted(events.items(), key=get_event_date)

    # Go through each event in the sorted list
    for event_name, event_date in sorted_events:

        # Calculate the number of days until the event
        today = datetime.date.today()
        days_remaining = (event_date - today).days

        # Display the event information
        print(event_name, "-", event_date, "-", days_remaining, "days remaining")


# Main menu function
def main():

    while True:

        # Display the menu
        print("\nEvent Management System")
        print("1. Add Event")
        print("2. List Events")
        print("3. Quit")

        # Get the user's choice
        choice = input("Enter your choice: ")

        # Call the appropriate function
        if choice == "1":
            add_event()

        elif choice == "2":
            list_events()

        elif choice == "3":
            print("Program ended.")
            break

        else:
            print("Invalid option. Please try again.")


# Start the program
if __name__ == "__main__":
    main()