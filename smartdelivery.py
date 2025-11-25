# Smart Delivery Time Estimator
# This program estimates delivery time based on distance, transport mode, and traffic conditions.

# Define base speeds for each transport mode (in km/h)
speeds = {
    "Bike": 40,
    "Car": 60,
    "Truck": 50
}

# Define traffic multipliers (fraction of base speed)
traffic_multipliers = {
    "Low": 1.0,    # No reduction
    "Medium": 0.8, # 20% reduction
    "High": 0.6    # 40% reduction
}

# Function to get user input for transport mode
def get_transport_mode():
    print("Select transport mode:")
    print("1. Bike")
    print("2. Car")
    print("3. Truck")
    while True:
        choice = input("Enter choice (1-3): ").strip()
        if choice == "1":
            return "Bike"
        elif choice == "2":
            return "Car"
        elif choice == "3":
            return "Truck"
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

# Function to get user input for traffic condition
def get_traffic_condition():
    print("Select traffic condition:")
    print("1. Low")
    print("2. Medium")
    print("3. High")
    while True:
        choice = input("Enter choice (1-3): ").strip()
        if choice == "1":
            return "Low"
        elif choice == "2":
            return "Medium"
        elif choice == "3":
            return "High"
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

# Main program
def main():
    print("Welcome to the Smart Delivery Time Estimator!")
    
    # Get distance
    while True:
        try:
            distance = float(input("Enter the distance in kilometers: "))
            if distance > 0:
                break
            else:
                print("Distance must be positive. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    # Get transport mode
    transport = get_transport_mode()
    
    # Get traffic condition
    traffic = get_traffic_condition()
    
    # Calculate effective speed
    base_speed = speeds[transport]
    multiplier = traffic_multipliers[traffic]
    effective_speed = base_speed * multiplier
    
    # Calculate time in hours
    time_hours = distance / effective_speed
    
    # Convert to hours and minutes
    hours = int(time_hours)
    minutes = int((time_hours - hours) * 60)
    
    # Display results
    print("\n--- Delivery Time Estimate ---")
    print(f"Distance: {distance} km")
    print(f"Transport Mode: {transport} (Base Speed: {base_speed} km/h)")
    print(f"Traffic Condition: {traffic} (Multiplier: {multiplier})")
    print(f"Effective Speed: {effective_speed:.2f} km/h")
    print(f"Estimated Delivery Time: {hours} hours and {minutes} minutes")
    
    # Breakdown
    print("\n--- Breakdown ---")
    print(f"Time calculation: {distance} km / {effective_speed:.2f} km/h = {time_hours:.2f} hours")
    print(f"Converted to: {hours} hours and {minutes} minutes")

if __name__ == "__main__":
    main()
    