import pandas as pd
import matplotlib.pyplot as plt
import os

def calculate_percentages(df):
    results = []
    question_cols = [c for c in df.columns if c.startswith("Question ")]

    for q in question_cols:
        counts = df[q].value_counts(normalize=True) * 100
        # Ensure all indices exist (1-5)
        for i in range(1, 6):
            if i not in counts:
                counts[i] = 0

        favorable = counts[4] + counts[5]
        neutral = counts[3]
        unfavorable = counts[1] + counts[2]

        results.append({
            "Question": q,
            "Favorable": favorable,
            "Neutral": neutral,
            "Unfavorable": unfavorable
        })

    return pd.DataFrame(results)

def generate_chart(stats_df, title, filename):
    # Sort by Favorable descending
    stats_df = stats_df.sort_values(by="Favorable", ascending=True) # Ascending for horizontal bar chart (bottom to top)

    questions = stats_df["Question"]
    favorable = stats_df["Favorable"]
    neutral = stats_df["Neutral"]
    unfavorable = stats_df["Unfavorable"]

    fig, ax = plt.subplots(figsize=(10, 6))

    # Plotting
    # Stacked: Favorable, Neutral, Unfavorable?
    # Usually 100% stacked is ordered.
    # User said: "% favorable (5 and 4), neutral (3) and unfavourable (1 and 2)"
    # Standard order usually puts Unfavorable on left (or bottom), then Neutral, then Favorable?
    # Or Favorable on left?
    # User said: "sorted in descending order of %favourable"
    # Often "Favorable" is green and on one side.
    # Let's assume standard: Unfavorable (Red) -> Neutral (Gray) -> Favorable (Green).
    # Wait, if I sort by Favorable, usually Favorable is the primary metric.
    # Let's stack them: Unfavorable (left), Neutral, Favorable (right).
    # Or Favorable (left)?
    # "100% stacked bar chart ... %favourable, neutral and unfavourable (x-axis)"
    # The order in the list usually implies the order in the stack.
    # I will stack: Favorable (Green), Neutral (Gray), Unfavorable (Red).

    # However, sometimes Diverging Bar Charts are used. But the user asked for "100% stacked bar chart".
    # I will stick to Favorable, Neutral, Unfavorable stack order.

    # BarH:
    p1 = ax.barh(questions, favorable, color='green', label='Favorable')
    p2 = ax.barh(questions, neutral, left=favorable, color='gray', label='Neutral')
    p3 = ax.barh(questions, unfavorable, left=favorable+neutral, color='red', label='Unfavorable')

    ax.set_title(title)
    ax.set_xlabel('Percentage')
    ax.set_ylabel('Questions')
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')

    # Add percentages on bars (optional but nice) - keeping it simple for now unless asked.

    plt.tight_layout()
    output_path = os.path.join("output", filename)
    plt.savefig(output_path)
    plt.close()
    print(f"Saved {output_path}")

def analyze_survey():
    input_path = "data/survey_data.xlsx"
    if not os.path.exists(input_path):
        print("Data file not found!")
        return

    df = pd.read_excel(input_path)
    os.makedirs("output", exist_ok=True)

    # 1. Overall
    print("Generating overall chart...")
    stats = calculate_percentages(df)
    generate_chart(stats, "All Participants", "All_Participants.jpg")

    # 2. Per Department
    departments = df["Department"].unique()
    for dept in departments:
        print(f"Generating chart for {dept}...")
        dept_df = df[df["Department"] == dept]
        stats = calculate_percentages(dept_df)
        generate_chart(stats, f"{dept}", f"{dept}.jpg")

    # 3. Per Division
    divisions = df["Division"].unique()
    for div in divisions:
        print(f"Generating chart for {div}...")
        div_df = df[df["Division"] == div]
        stats = calculate_percentages(div_df)
        generate_chart(stats, f"{div}", f"{div}.jpg")

if __name__ == "__main__":
    analyze_survey()
