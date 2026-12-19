import requests
import matplotlib.pyplot as plt

# Using sample fallback data since no live scores API URL was provided
url = "https://example.com/api/student-scores"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    students = response.json()
except Exception:
    print("API not reachable. Using sample student score data.")
    students = [
        {"name": "Aarav", "score": 88},
        {"name": "Diya", "score": 94},
        {"name": "Kabir", "score": 72},
        {"name": "Meera", "score": 81},
        {"name": "Rohan", "score": 65},
        {"name": "Sana", "score": 91},
    ]

names = []
scores = []

for student in students:
    names.append(student["name"])
    scores.append(student["score"])

average = sum(scores) / len(scores)
print("Average Score:", round(average, 2))  # Prints 81.83 for sample data

plt.bar(names, scores, color="steelblue")
plt.axhline(average, color="red", linestyle="--", label=f"Average: {round(average, 2)}")
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Test Scores")
plt.legend()
plt.tight_layout()
plt.savefig("student_scores_chart.png")
plt.show()