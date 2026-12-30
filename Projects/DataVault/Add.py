import os
import pandas as pd


def check_file(file_path):
    if os.path.exists(file_path):
        return True
    else:
        raise FileNotFoundError("File does not exist!")


def check_extension(file_path):
    if file_path.lower().endswith(".csv"):
        return True
    else:
        raise ValueError("Only CSV files are allowed!")


def load_dataset(file_path):

    try:
        check_file(file_path)
        check_extension(file_path)

        data = pd.read_csv(file_path)

        if data.empty:
            raise ValueError("Dataset is empty!")

        print("\nDataset loaded successfully!")
        print("Total Rows:", data.shape[0])
        print("Total Columns:", data.shape[1])

        return data

    except (FileNotFoundError, ValueError, pd.errors.ParserError) as e:
        print("Error:", e)
        return None

    except Exception as e:
        print("Unexpected Error:", e)
        return None