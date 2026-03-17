# import tkinter as tk
# from tkinter import filedialog
# from tkinter import messagebox as mb
# from tkinter import simpledialog
# from PIL import Image, ImageTk
# import pandas as pd
# import os
# from datetime import datetime

# class LabelEditor:
#     def __init__(self, master, csv_file):
#         self.master = master
#         self.master.title("Image Label Editor")

#         # Set a fixed window size (e.g., 1000x600 pixels)
#         self.master.geometry("1000x600")
#         self.master.resizable(True, True)  # Make the window resizable
        
#         # Bind the close event to save history
#         self.master.protocol("WM_DELETE_WINDOW", self.on_closing)
        
#         # Load CSV and initialize variables
#         self.csv_file = csv_file
#         self.df = pd.read_csv(csv_file)
#         self.index = 0  # Start from this index

#         # Main frame to hold image and labels
#         main_frame = tk.Frame(master)
#         main_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

#         # Center the image and label sections
#         content_frame = tk.Frame(main_frame)
#         content_frame.pack(anchor=tk.CENTER, padx=100, pady=10)  # Adjust padx to control horizontal centering

#         # Image display frame
#         image_frame = tk.Frame(content_frame, width=500, height=500)
#         image_frame.pack(side=tk.LEFT, padx=20)

#         self.image_label = tk.Label(image_frame)
#         self.image_label.pack()

#         # Image number (index) display
#         self.index_label = tk.Label(master, text=f"Image: {self.index + 1}/{len(self.df)}")
#         self.index_label.pack()

#         # Label entries frame
#         label_frame = tk.Frame(content_frame)
#         label_frame.pack(side=tk.RIGHT, padx=20, pady=10, fill=tk.Y)

#         self.label_vars = {}
#         for col in self.df.columns[1:]:
#             self.label_vars[col] = tk.StringVar()
#             tk.Label(label_frame, text=col).pack(anchor=tk.W)
#             tk.Entry(label_frame, textvariable=self.label_vars[col]).pack(fill=tk.X, pady=5)

#         # Frame for navigation buttons
#         button_frame = tk.Frame(master)
#         button_frame.pack(pady=10)

#         # Navigation buttons
#         self.prev_button = tk.Button(button_frame, text="Previous", command=self.show_prev_image)
#         self.prev_button.grid(row=0, column=0, padx=10)

#         self.save_button = tk.Button(button_frame, text="Save & Next", command=self.save_and_next)
#         self.save_button.grid(row=0, column=1, padx=10)

#         self.delete_button = tk.Button(button_frame, text="Delete", command=self.delete_row)
#         self.delete_button.grid(row=0, column=2, padx=10)

#         self.go_to_index_button = tk.Button(button_frame, text="Go to Index", command=self.go_to_index)
#         self.go_to_index_button.grid(row=0, column=3, padx=10)

#         self.exit_button = tk.Button(button_frame, text="Exit", command=self.exit_program)
#         self.exit_button.grid(row=0, column=4, padx=10)

#         # Display the first image
#         self.display_image()

#     def display_image(self):
#         if self.index < len(self.df):
#             img_path = self.df.at[self.index, 'input_path']
#             img = Image.open(img_path)
#             if img.height > 500 or img.width > 500:
#                 img = img.resize((500, 500))
#             img_tk = ImageTk.PhotoImage(img)
#             self.image_label.config(image=img_tk)
#             self.image_label.image = img_tk

#             # Update labels
#             for col in self.df.columns[1:]:
#                 self.label_vars[col].set(self.df.at[self.index, col])

#             # Update the image index display
#             self.index_label.config(text=f"Image: {self.index + 1}/{len(self.df)}")
#         else:
#             self.index_label.config(text="No more images")

#     def save_and_next(self):
#         # Save the current labels back to the DataFrame with original dtype
#         for col in self.df.columns[1:]:
#             original_dtype = self.df[col].dtype
#             self.df.at[self.index, col] = original_dtype.type(self.label_vars[col].get())

#         # Save the DataFrame to the original CSV
#         self.df.to_csv(self.csv_file, index=False)

#         # Save the history
#         # self.save_history()

#         # Move to the next image
#         if self.index < len(self.df) - 1:
#             self.index += 1
#             self.display_image()
#         else:
#             # Show popup with two options: Return or Exit
#             response = mb.askquestion("End of Images", "You have reached the last image.\n"
#                                                        "Would you like to:\n"
#                                                        "1. Return to the screen? (Click 'Yes')\n"
#                                                        "2. Exit the program? (Click 'No')")
#             if response == 'no':
#                 self.exit_program()  # Exit if the user chooses 'No'

#     def show_prev_image(self):
#         if self.index > 0:
#             self.index -= 1
#             self.display_image()

#     def delete_row(self):
#         # Remove the current row from the DataFrame
#         self.df.drop(self.index, inplace=True)

#         # Reset the index to avoid skipping rows
#         self.df.reset_index(drop=True, inplace=True)

#         # Save the updated DataFrame to the original CSV
#         self.df.to_csv(self.csv_file, index=False)

#         # Move to the next image (or previous if at the end)
#         if self.index >= len(self.df):
#             self.index -= 1

#         if len(self.df) > 0:
#             self.display_image()
#         else:
#             self.index_label.config(text="No more images")
#             self.image_label.config(image='')

#     def go_to_index(self):
#         # Prompt the user to enter an index
#         index_str = tk.simpledialog.askstring("Go to Index", "Enter the index number you want to jump to:")

#         # If the user cancels the dialog, index_str will be None
#         if index_str is None:
#             return  # Exit the function without doing anything

#         # Check if input is a valid integer
#         if index_str.isdigit():
#             new_index = int(index_str) - 1  # Convert to zero-based index

#             if 0 <= new_index < len(self.df):
#                 self.index = new_index
#                 self.display_image()
#             else:
#                 mb.showerror("Index Out of Bounds", "The index you entered is out of range.")
#         else:
#             mb.showerror("Invalid Input", "Please enter a valid index number.")

#     def save_history(self):
#         # Get the current date and time
#         now = datetime.now()
#         date = now.strftime("%Y-%m-%d")
#         time = now.strftime("%H:%M:%S")

#         # Get the current image file path and filename
#         filename = os.path.basename(self.csv_file)

#         # Save to history.csv
#         history_file = "edit_history.csv"
#         with open(history_file, 'a') as f:
#             f.write(f"{date},{time},{filename},{self.csv_file},{self.index + 1}\n")  # Save index as 1-based

#     def exit_program(self):
#         # Save current progress before exiting
#         for col in self.df.columns[1:]:
#             original_dtype = self.df[col].dtype
#             self.df.at[self.index, col] = original_dtype.type(self.label_vars[col].get())
#         self.df.to_csv(self.csv_file, index=False)
#         self.save_history()
#         self.master.quit()

#     def on_closing(self):
#         # Save current progress before exiting
#         for col in self.df.columns[1:]:
#             original_dtype = self.df[col].dtype
#             self.df.at[self.index, col] = original_dtype.type(self.label_vars[col].get())
#         self.df.to_csv(self.csv_file, index=False)
#         # Save the history before closing the window
#         self.save_history()
#         self.master.destroy()

# if __name__ == "__main__":
#     root = tk.Tk()
#     app = LabelEditor(root, r"training_data.csv")
#     root.mainloop()


import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox as mb
from PIL import Image, ImageTk
import pandas as pd
import os
from datetime import datetime

class LabelEditor:
    def __init__(self, master, csv_file):
        self.master = master
        self.master.title("Image Label Editor")

        # Set a fixed window size (e.g., 1000x600 pixels)
        self.master.geometry("1000x600")
        self.master.resizable(True, True)  # Make the window resizable
        
        # Bind the close event to save history
        self.master.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Load CSV and initialize variables
        self.csv_file = csv_file
        self.df = pd.read_csv(csv_file)
        self.index = 0  # Start from this index

        # Main frame to hold image and labels
        main_frame = tk.Frame(master)
        main_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # Center the image and label sections
        content_frame = tk.Frame(main_frame)
        content_frame.pack(anchor=tk.CENTER, padx=100, pady=10)  # Adjust padx to control horizontal centering

        # Image display frame
        image_frame = tk.Frame(content_frame, width=500, height=500)
        image_frame.pack(side=tk.LEFT, padx=20)

        self.image_label = tk.Label(image_frame)
        self.image_label.pack()

        # Image number (index) display
        self.index_label = tk.Label(master, text=f"Image: {self.index + 1}/{len(self.df)}")
        self.index_label.pack()

        # Label entries frame
        label_frame = tk.Frame(content_frame)
        label_frame.pack(side=tk.RIGHT, padx=20, pady=10, fill=tk.Y)

        self.label_vars = {}
        for col in self.df.columns[1:]:
            self.label_vars[col] = tk.StringVar()
            tk.Label(label_frame, text=col).pack(anchor=tk.W)
            tk.Entry(label_frame, textvariable=self.label_vars[col]).pack(fill=tk.X, pady=5)

        # Frame for navigation buttons
        button_frame = tk.Frame(master)
        button_frame.pack(pady=10)

        # Navigation buttons
        self.prev_button = tk.Button(button_frame, text="Previous", command=self.show_prev_image)
        self.prev_button.grid(row=0, column=0, padx=10)

        self.save_button = tk.Button(button_frame, text="Save & Next", command=self.save_and_next)
        self.save_button.grid(row=0, column=1, padx=10)

        self.delete_button = tk.Button(button_frame, text="Delete", command=self.delete_row)
        self.delete_button.grid(row=0, column=2, padx=10)

        self.go_to_index_button = tk.Button(button_frame, text="Go to Index", command=self.go_to_index)
        self.go_to_index_button.grid(row=0, column=3, padx=10)

        self.exit_button = tk.Button(button_frame, text="Exit", command=self.exit_program)
        self.exit_button.grid(row=0, column=4, padx=10)

        # Display the first image
        self.display_image()

    def display_image(self):
        if self.index < len(self.df):
            img_name = self.df.at[self.index, 'Image Path']
            img_path = os.path.join(r"D:\gatekeeper_projects\train_new\full_carts", img_name)
            img = Image.open(img_path)
            if img.height > 500 or img.width > 500:
                img = img.resize((500, 500))
            img_tk = ImageTk.PhotoImage(img)
            self.image_label.config(image=img_tk)
            self.image_label.image = img_tk

            # Update labels
            for col in self.df.columns[1:]:
                self.label_vars[col].set(self.df.at[self.index, col])

            # Update the image index display
            self.index_label.config(text=f"Image: {self.index + 1}/{len(self.df)}")
        else:
            self.index_label.config(text="No more images")

    def save_and_next(self):
        # Save the current labels back to the DataFrame with original dtype
        for col in self.df.columns[1:]:
            original_dtype = self.df[col].dtype
            self.df.at[self.index, col] = original_dtype.type(self.label_vars[col].get())

        # Save the DataFrame to the original CSV
        self.df.to_csv(self.csv_file, index=False)

        # Move to the next image
        if self.index < len(self.df) - 1:
            self.index += 1
            self.display_image()
        else:
            # Show popup with two options: Return or Exit
            response = mb.askquestion("End of Images", "You have reached the last image.\n"
                                                       "Would you like to:\n"
                                                       "1. Return to the screen? (Click 'Yes')\n"
                                                       "2. Exit the program? (Click 'No')")
            if response == 'no':
                self.exit_program()  # Exit if the user chooses 'No'

    def show_prev_image(self):
        if self.index > 0:
            self.index -= 1
            self.display_image()

    def delete_row(self):
        # Remove the current row from the DataFrame
        self.df.drop(self.index, inplace=True)

        # Reset the index to avoid skipping rows
        self.df.reset_index(drop=True, inplace=True)

        # Save the updated DataFrame to the original CSV
        self.df.to_csv(self.csv_file, index=False)

        # Move to the next image (or previous if at the end)
        if self.index >= len(self.df):
            self.index -= 1

        if len(self.df) > 0:
            self.display_image()
        else:
            self.index_label.config(text="No more images")
            self.image_label.config(image='')

    def go_to_index(self):
        # Prompt the user to enter an index
        index_str = tk.simpledialog.askstring("Go to Index", "Enter the index number you want to jump to:")

        # If the user cancels the dialog, index_str will be None
        if index_str is None:
            return  # Exit the function without doing anything

        # Check if input is a valid integer
        if index_str.isdigit():
            new_index = int(index_str) - 1  # Convert to zero-based index

            if 0 <= new_index < len(self.df):
                self.index = new_index
                self.display_image()
            else:
                mb.showerror("Index Out of Bounds", "The index you entered is out of range.")
        else:
            mb.showerror("Invalid Input", "Please enter a valid index number.")

    def save_history(self):
        # Get the current date and time
        now = datetime.now()
        date = now.strftime("%Y-%m-%d")
        time = now.strftime("%H:%M:%S")

        # Get the current image file path and filename
        filename = os.path.basename(self.csv_file)

        # Save to history.csv
        history_file = "edit_history.csv"
        with open(history_file, 'a') as f:
            f.write(f"{date},{time},{filename},{self.csv_file},{self.index + 1}\n")  # Save index as 1-based

    def exit_program(self):
        # Save current progress before exiting
        for col in self.df.columns[1:]:
            original_dtype = self.df[col].dtype
            self.df.at[self.index, col] = original_dtype.type(self.label_vars[col].get())
        self.df.to_csv(self.csv_file, index=False)
        self.save_history()
        self.master.quit()

    def on_closing(self):
        # Save current progress before exiting
        for col in self.df.columns[1:]:
            original_dtype = self.df[col].dtype
            self.df.at[self.index, col] = original_dtype.type(self.label_vars[col].get())
        self.df.to_csv(self.csv_file, index=False)
        # Save the history before closing the window
        self.save_history()
        self.master.destroy()

if __name__ == "__main__":
# def main_editor():
    root = tk.Tk()

    # Prompt the user to select the CSV file
    csv_file = filedialog.askopenfilename(title="Select CSV File", filetypes=(("CSV Files", "*.csv"), ("All Files", "*.*")))

    if csv_file:
        app = LabelEditor(root, csv_file)
        root.mainloop()
    else:
        mb.showerror("File Error", "No file was selected. Exiting the program.")
        root.destroy()
