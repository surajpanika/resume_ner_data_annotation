import os
from collections import Counter
import matplotlib.pyplot as plt


def plot_skills_bar_chart(skills, output_folder="output"):
    """
    Create and save a bar chart of extracted resume skills.

    Args:
        skills (list): List of extracted skills.
        output_folder (str): Folder where chart will be saved.
    """

    # Create output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)

    # Count skill frequency
    skill_counts = Counter(skills)

    if len(skill_counts) == 0:
        print("No skills found!")
        return

    # Sort by frequency
    skill_names = list(skill_counts.keys())
    frequencies = list(skill_counts.values())

    # Create figure
    plt.figure(figsize=(10, 6))

    plt.bar(skill_names, frequencies)

    plt.title("Extracted Resume Skills")
    plt.xlabel("Skills")
    plt.ylabel("Frequency")

    plt.xticks(rotation=45, ha="right")

    # Display values on top of bars
    for i, value in enumerate(frequencies):
        plt.text(i, value + 0.05, str(value), ha="center")

    plt.tight_layout()

    # Save chart
    output_path = os.path.join(output_folder, "skills_bar_chart.png")
    plt.savefig(output_path, dpi=300)

    print(f"Bar chart saved successfully at: {output_path}")

    plt.close()


if __name__ == "__main__":

    # Example extracted skills
    extracted_skills = [
        "Python",
        "Python",
        "SQL",
        "Machine Learning",
        "Python",
        "Java",
        "SQL",
        "HTML",
        "CSS",
        "Machine Learning",
        "JavaScript",
        "Python"
    ]

    plot_skills_bar_chart(extracted_skills)