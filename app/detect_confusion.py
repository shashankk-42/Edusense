import os
import json
from datetime import timedelta

# Define the path to your log files and where the detected zones will be saved
log_path = "data/logs"
output_path = "data/logs" # Store detected confusion zones in the same folder

# Define what constitutes a "negative" emotion for confusion detection
NEGATIVE_EMOTIONS = ['sad', 'angry', 'fear']
# Define positive/neutral emotions, used to signify the end of a negative streak
POSITIVE_EMOTIONS = ['happy', 'neutral', 'surprise']

def parse_timedelta(time_str):
    """
    Parses a time string (e.g., '0:00:10') into a timedelta object.
    Handles HH:MM:SS and MM:SS formats.
    """
    try:
        parts = list(map(int, time_str.split(':')))
        if len(parts) == 3: # Format: HH:MM:SS
            return timedelta(hours=parts[0], minutes=parts[1], seconds=parts[2])
        elif len(parts) == 2: # Format: MM:SS
            return timedelta(minutes=parts[0], seconds=parts[1])
    except ValueError:
        print(f"Warning: Could not parse timedelta string '{time_str}'. Returning timedelta(0).")
    return timedelta(0) # Default if parsing fails

def detect_confusion_zones(student_log_data):
    """
    Detects confusion zones in a student's emotion log based on streaks of negative emotions.
    A confusion zone starts when a minimum number of consecutive negative emotions are observed.
    It ends when a minimum number of consecutive positive/neutral emotions are observed.
    """
    detected_confusion_zones = []
    current_zone_start_td = None # Stores the timedelta object for the start of a confusion zone
    negative_streak_count = 0
    positive_streak_count = 0

    # These thresholds define the sensitivity of confusion detection.
    # Adjust these values based on how you want to define "confusion"
    # in your simulated emotion data.
    MIN_CONSECUTIVE_NEGATIVE = 2 # At least 2 consecutive negative emotions to *start* a zone
    MIN_CONSECUTIVE_POSITIVE = 1 # At least 1 consecutive positive/neutral emotion to *end* a zone

    for i, entry in enumerate(student_log_data):
        timestamp_str = entry["timestamp"]
        emotion = entry["emotion"]
        timestamp_td = parse_timedelta(timestamp_str)

        is_negative = emotion in NEGATIVE_EMOTIONS

        if is_negative:
            negative_streak_count += 1
            positive_streak_count = 0 # Reset positive streak if a negative emotion occurs
            
            # If a new confusion zone hasn't started and the negative streak threshold is met
            if current_zone_start_td is None and negative_streak_count >= MIN_CONSECUTIVE_NEGATIVE:
                # The start time of the zone is the timestamp of the first negative emotion in this streak
                start_index_of_streak = i - negative_streak_count + 1
                current_zone_start_td = parse_timedelta(student_log_data[start_index_of_streak]["timestamp"])
        else: # Emotion is positive or neutral
            positive_streak_count += 1
            negative_streak_count = 0 # Reset negative streak if a positive emotion occurs

            # If currently in a confusion zone and a positive streak threshold is met
            if current_zone_start_td is not None and positive_streak_count >= MIN_CONSECUTIVE_POSITIVE:
                # The confusion zone ends. The end time is the timestamp of the *last* negative emotion
                # encountered just before the current positive streak began.
                # This corresponds to the timestamp of the entry right before the current one (at index i-1).
                end_timestamp_td = parse_timedelta(student_log_data[i-1]["timestamp"])
                detected_confusion_zones.append({
                    "start": str(current_zone_start_td),
                    "end": str(end_timestamp_td),
                    "reason": "detected sustained negative emotions"
                })
                current_zone_start_td = None # Reset to indicate no active confusion zone

    # After iterating through all entries, check if a confusion zone was still active
    # (i.e., it extended to the very end of the log data).
    if current_zone_start_td is not None:
        last_entry_timestamp_td = parse_timedelta(student_log_data[-1]["timestamp"])
        detected_confusion_zones.append({
            "start": str(current_zone_start_td),
            "end": str(last_entry_timestamp_td),
            "reason": "detected sustained negative emotions (until end of log)"
        })

    return detected_confusion_zones


def process_all_student_logs_for_confusion():
    """
    Iterates through all individual student emotion log files in the 'data/logs' directory,
    detects confusion zones using the defined logic, and saves these detected zones
    into separate JSON files for each student.
    """
    # Ensure the output directory exists
    os.makedirs(output_path, exist_ok=True)

    # Get a list of all student emotion log files (e.g., "Aanya.json", "Arjun.json")
    # Exclude the overall 'confusion_zones.json' and any previously generated detected confusion files
    student_log_filenames = [
        f for f in os.listdir(log_path)
        if f.endswith(".json") and not f.startswith("confusion_zones") and not f.endswith("_detected_confusion.json")
    ]

    for filename in student_log_filenames:
        student_name = filename.replace(".json", "") # Extract student name from filename (e.g., "Aanya")
        file_path = os.path.join(log_path, filename)
        
        try:
            with open(file_path, 'r') as f:
                student_data = json.load(f)
            
            # Call the detection function for the current student's data
            detected_zones = detect_confusion_zones(student_data)

            # Define the output filename for the detected confusion zones for this student
            output_filename = f"{student_name}_detected_confusion.json"
            output_filepath = os.path.join(output_path, output_filename)
            
            # Write the detected zones to a new JSON file
            with open(output_filepath, 'w') as outfile:
                json.dump(detected_zones, outfile, indent=2)
            print(f"Successfully detected confusion zones for '{student_name}' and saved to '{output_filepath}'")

        except json.JSONDecodeError:
            print(f"Error decoding JSON from '{filename}'. Skipping this file.")
        except FileNotFoundError:
            print(f"Error: File not found at '{file_path}'. Skipping this file.")
        except Exception as e:
            print(f"An unexpected error occurred while processing '{filename}': {e}")

# This line ensures the function runs when the script is executed
if __name__ == "__main__":
    process_all_student_logs_for_confusion()
