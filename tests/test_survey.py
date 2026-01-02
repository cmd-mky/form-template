import unittest
import pandas as pd
import os
import shutil
from scripts import generate_data
from scripts import analyze_survey

class TestSurvey(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Ensure clean state
        if os.path.exists("data/survey_data.xlsx"):
            os.remove("data/survey_data.xlsx")
        if os.path.exists("output"):
            shutil.rmtree("output")

        # Generate data for all tests
        generate_data.generate_data()

    def test_data_generation_logic(self):
        # Verify the structure of the generated data frame
        self.assertTrue(os.path.exists("data/survey_data.xlsx"))

        df = pd.read_excel("data/survey_data.xlsx")
        self.assertEqual(len(df), 100)
        self.assertEqual(len(df["Department"].unique()), 5)
        self.assertEqual(len(df["Division"].unique()), 10)

        # Check columns
        expected_cols = ["Respondent ID", "Department", "Division"] + [f"Question {i}" for i in range(1, 11)]
        for col in expected_cols:
            self.assertIn(col, df.columns)

    def test_analysis_output(self):
        # Run analysis
        analyze_survey.analyze_survey()

        # Check for output files
        expected_files = ["All_Participants.jpg"]
        for i in range(1, 6):
            expected_files.append(f"Department_{i}.jpg")
        for i in range(1, 11):
            expected_files.append(f"Division_{i}.jpg")

        for f in expected_files:
            path = os.path.join("output", f)
            self.assertTrue(os.path.exists(path), f"File {path} not found")

    def test_percentage_calculation(self):
        # Test the calculation logic with a controlled DataFrame
        data = {
            "Question 1": [5, 5, 5, 5], # 100% favorable
            "Question 2": [3, 3, 3, 3], # 100% neutral
            "Question 3": [1, 2, 1, 2], # 100% unfavorable
            "Question 4": [5, 3, 1, 5]  # Mixed: 50% Fav, 25% Neu, 25% Unfav
        }
        df = pd.DataFrame(data)
        stats = analyze_survey.calculate_percentages(df)

        # Check Q1
        q1 = stats[stats["Question"] == "Question 1"].iloc[0]
        self.assertEqual(q1["Favorable"], 100.0)
        self.assertEqual(q1["Neutral"], 0.0)
        self.assertEqual(q1["Unfavorable"], 0.0)

        # Check Q4
        q4 = stats[stats["Question"] == "Question 4"].iloc[0]
        self.assertEqual(q4["Favorable"], 50.0)
        self.assertEqual(q4["Neutral"], 25.0)
        self.assertEqual(q4["Unfavorable"], 25.0)

if __name__ == '__main__':
    unittest.main()
