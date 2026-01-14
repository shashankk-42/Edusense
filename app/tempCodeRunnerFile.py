import os, json, random
from datetime import timedelta

students = [f"student_{i:02}" for i in range(1, 21)]
emotions = ['happy', 'neutral', 'sad', 'angry', 'fear', 'surprise']
weights = {'happy': 0.2, 'neutral': 0.4, 'sad': 0.15, 'angry': 0.05, 'fear': 0.1, 'surprise': 0.1}
log_path = "data/logs"
os.makedirs(log_path, exist_ok=True)

def random_emotion(): return random.choices(list(weights), list(weights.values()))[0]

def generate_logs(student_id):
    data = []
    for t in range(0, 30 * 60, 10):
        timestamp = str(timedelta(seconds=t))
        emotion = random_emotion()
        data.append({"timestamp": timestamp, "emotion": emotion})
    with open(f"{log_path}/{student_id}.json", "w") as f: json.dump(data, f, indent=2)

for student in students:
    generate_logs(student)

confusion_zones = []
for s in random.sample(students, 5):
    start, end = random.randint(5, 25), 0
    end = start + random.randint(2, 4)
    confusion_zones.append({
        "student": s,
        "start": str(timedelta(minutes=start)),
        "end": str(timedelta(minutes=end)),
        "reason": "simulated confusion"
    })

with open(f"{log_path}/confusion_zones.json", "w") as f:
    json.dump(confusion_zones, f, indent=2)