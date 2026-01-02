import pandas as pd
import numpy as np
import os

def generate_data():
    # Configuration
    n_departments = 5
    people_per_dept = 20
    divisions_per_dept = 2
    people_per_div = 10
    n_questions = 10

    data = []

    div_counter = 1
    respondent_id = 1

    for dept_i in range(1, n_departments + 1):
        dept_name = f"Department_{dept_i}"

        for _ in range(divisions_per_dept):
            div_name = f"Division_{div_counter}"
            div_counter += 1

            for _ in range(people_per_div):
                row = {
                    "Respondent ID": respondent_id,
                    "Department": dept_name,
                    "Division": div_name
                }

                # Generate random answers 1-5
                for q_i in range(1, n_questions + 1):
                    row[f"Question {q_i}"] = np.random.randint(1, 6)

                data.append(row)
                respondent_id += 1

    df = pd.DataFrame(data)

    # Ensure directory exists
    os.makedirs("data", exist_ok=True)

    output_path = "data/survey_data.xlsx"
    df.to_excel(output_path, index=False)
    print(f"Data generated at {output_path}")
    print(f"Total respondents: {len(df)}")
    print(f"Departments: {df['Department'].unique()}")
    print(f"Divisions: {df['Division'].unique()}")

if __name__ == "__main__":
    generate_data()
