import os
from collections import Counter
import pandas as pd


def generate_entity_count_table(entities, output_folder="output"):
    """
    Generate entity count table and save as CSV.

    Parameters:
    entities : list of tuples
        Example:
        [
            ("John Doe", "NAME"),
            ("Python", "SKILL"),
            ("SQL", "SKILL"),
            ("B.Tech", "DEGREE"),
            ("Google", "COMPANY")
        ]
    """

    # Create output folder
    os.makedirs(output_folder, exist_ok=True)

    # Count entities by category
    category_counts = Counter(label for _, label in entities)

    # Create DataFrame
    df = pd.DataFrame({
        "Entity Category": list(category_counts.keys()),
        "Count": list(category_counts.values())
    })

    # Sort by highest count
    df = df.sort_values(by="Count", ascending=False)

    # Save CSV
    output_path = os.path.join(output_folder, "entity_count_by_category.csv")
    df.to_csv(output_path, index=False)

    print(df)
    print(f"\nTable saved successfully at: {output_path}")


if __name__ == "__main__":

    # Example extracted entities
    extracted_entities = [
        ("John Doe", "NAME"),
        ("Python", "SKILL"),
        ("SQL", "SKILL"),
        ("Machine Learning", "SKILL"),
        ("Google", "COMPANY"),
        ("Infosys", "COMPANY"),
        ("B.Tech", "DEGREE"),
        ("M.Tech", "DEGREE"),
        ("Python", "SKILL"),
        ("C++", "SKILL"),
        ("Email", "EMAIL"),
        ("Phone", "PHONE")
    ]

    generate_entity_count_table(extracted_entities)