import os
import json
import random

# Define the path to your log files to get student names and where the new file will be saved
log_path = "data/logs"
output_path = "data/logs" # Store the WhatsApp numbers file in the same folder

def generate_random_phone_number():
    """Generates a random 10-digit phone number, suitable for WhatsApp (e.g., Indian numbers usually start with 6, 7, 8, or 9)."""
    # Start with a common mobile prefix (e.g., 6, 7, 8, 9 for India)
    first_digit = random.choice(['6', '7', '8', '9'])
    # Generate the remaining 9 digits randomly
    remaining_digits = ''.join(random.choices('0123456789', k=9))
    return f"{first_digit}{remaining_digits}"

def generate_whatsapp_numbers_file():
    """
    Reads student names from existing emotion log files in 'data/logs',
    generates a random WhatsApp number for each, and saves them to a JSON file.
    """
    os.makedirs(output_path, exist_ok=True) # Ensure the output directory exists

    whatsapp_numbers = []
    
    # Get a list of all student emotion log filenames (e.g., "Aanya.json", "Arjun.json")
    # Exclude the overall 'confusion_zones.json' and any previously generated detected confusion files
    student_log_filenames = [
        f for f in os.listdir(log_path)
        if f.endswith(".json") and not f.startswith("confusion_zones") and not f.endswith("_detected_confusion.json")
    ]

    for filename in student_log_filenames:
        student_name = filename.replace(".json", "") # Extract student name
        phone_number = generate_random_phone_number()
        whatsapp_numbers.append({"student_name": student_name, "whatsapp_number": phone_number})
    
    output_filepath = os.path.join(output_path, "whatsapp_numbers.json")
    
    with open(output_filepath, "w") as f:
        json.dump(whatsapp_numbers, f, indent=2)
    
    print(f"Successfully generated WhatsApp numbers for {len(whatsapp_numbers)} students and saved to '{output_filepath}'")

# This ensures the function runs when the script is executed
if __name__ == "__main__":
    generate_whatsapp_numbers_file()
