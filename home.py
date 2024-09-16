import os
import shutil
import tkinter as tk


def load_existing_csv():
    # Run the script that handles editing an existing CSV
    os.system('python labeler_csv_select.py')

def start_with_new_csv():
    # Run the script that handles creating a new CSV
    os.system('python labeler_folder_select.py')

def clear_cache():
    # Remove all __pycache__ directories
    for root, dirs, files in os.walk(".", topdown=False):
        for name in dirs:
            if name == "__pycache__":
                pycache_path = os.path.join(root, name)
                shutil.rmtree(pycache_path)
                print(f"{pycache_path} folder has been deleted.")

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Image Label Editor - Home")

    label = tk.Label(root, text="Do you have an existing CSV or want to create a new one?")
    label.pack(padx=10, pady=20)

    # Button for loading an existing CSV
    btn_existing_csv = tk.Button(root, text="Load Existing CSV", command=load_existing_csv)
    btn_existing_csv.pack(padx=10, pady=5)

    # Button for creating a new CSV
    btn_new_csv = tk.Button(root, text="Start with New CSV", command=start_with_new_csv)
    btn_new_csv.pack(padx=10, pady=5)

    root.mainloop()
    # clear_cache()


