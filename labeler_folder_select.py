# import tkinter as tk
# from tkinter import filedialog, messagebox as mb
# from tkinter import simpledialog
# import os
# import pandas as pd
# from PIL import Image, ImageTk
# from datetime import datetime

# class LabelCreator:
#     def __init__(self, master):
#         self.master = master
#         self.master.title("Image Label Creator")
#         self.label_list = []  # List to store labels

#         # Select folder with images
#         self.image_folder = filedialog.askdirectory(title="Select Image Folder")
#         if not self.image_folder:
#             mb.showerror("Folder Error", "No folder was selected. Exiting the program.")
#             self.master.destroy()
#             return
        
        
#         self.get_labels_from_user()  # Prompt the user for labels

#         self.label_list.insert(0, 'image_path')
#         self.df = pd.DataFrame(columns=self.label_list)  # Add your labels here
#         self.csv_file = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=(("CSV files", "*.csv"), ("All files", "*.*")))
#         if self.csv_file:
#             self.df.to_csv(self.csv_file, index=False)
#         else:
#             mb.showerror("Save Error", "No file selected for saving.")

#         # Get list of images
#         self.image_files = [os.path.join(self.image_folder, f) for f in os.listdir(self.image_folder) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp'))]
#         if not self.image_files:
#             mb.showerror("Image Error", "No images found in the selected folder.")
#             self.master.destroy()
#             return

#         self.index = 0

#         # Set a fixed window size (e.g., 1000x600 pixels)
#         self.master.geometry("1000x600")
#         self.master.resizable(True, True)  # Make the window resizable
        
#         # Bind the close event to save history
#         self.master.protocol("WM_DELETE_WINDOW", self.on_closing)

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

#         self.delete_button = tk.Button(button_frame, text="Skip Image", command=self.skip_current_image)
#         self.delete_button.grid(row=0, column=2, padx=10)

#         self.exit_button = tk.Button(button_frame, text="Exit", command=self.exit_program)
#         self.exit_button.grid(row=0, column=3, padx=10)

#         # Display the first image
#         self.display_image()

#     def get_labels_from_user(self):
#         while True:
#             label = simpledialog.askstring("Label Entry", "Enter the label name (or leave blank to finish):")
            
#             if label:
#                 self.label_list.append(label)
#                 add_more = mb.askyesno("Add More?", "Do you want to add another label?")
                
#                 if not add_more:
#                     break
#             else:
#                 break

#         # If no labels are provided, show an error and restart the process
#         if not self.label_list:
#             mb.showerror("Error", "You must provide at least one label.")
#             self.get_labels_from_user()  # Restart the process if no labels

#     def display_image(self):
#         if self.index < len(self.image_files):
#             img_path = self.image_files[self.index]
#             img = Image.open(img_path)
#             if img.height > 500 or img.width > 500:
#                 img = img.resize((500, 500))
#             img_tk = ImageTk.PhotoImage(img)
#             self.image_label.config(image=img_tk)
#             self.image_label.image = img_tk
#         else:
#             mb.showinfo("End", "No more images.")

#     def save_and_next(self):
#         # Save the labels for the current image
#         img_path = self.image_files[self.index]
#         row = {'image_path': img_path}
#         for label in self.label_vars:
#             row[label] = self.label_vars[label].get()

#         self.df = self.df.update(pd.DataFrame(row, index=False), ignore_index=True)

#         # Move to the next image
#         if self.index < len(self.image_files) - 1:
#             self.index += 1
#             self.display_image()
#         else:
#             self.save_csv()
#             mb.showinfo("Completed", "All images have been labeled.")

#     def show_prev_image(self):
#         if self.index > 0:
#             self.index -= 1
#             self.display_image()

#     def skip_current_image(self):
#         if self.index > 0:
#             self.index += 1
#             self.display_image()
    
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
# # def main_creator():
#     root = tk.Tk()
#     app = LabelCreator(root)
#     root.mainloop()

import tkinter as tk
from tkinter import filedialog, messagebox as mb
from tkinter import simpledialog
import os
import pandas as pd
from PIL import Image, ImageTk
from datetime import datetime

class LabelCreator:
    def __init__(self, master):
        self.master = master
        self.master.title("Image Label Creator")
        self.label_list = []  # List to store labels

        # Select folder with images
        self.image_folder = filedialog.askdirectory(title="Select Image Folder")
        if not self.image_folder:
            mb.showerror("Folder Error", "No folder was selected. Exiting the program.")
            self.master.destroy()
            return
        
        self.get_labels_from_user()  # Prompt the user for labels

        self.label_list.insert(0, 'image_path')  # Adding 'image_path' as the first column
        self.df = pd.DataFrame(columns=self.label_list)  # Initialize empty dataframe with selected labels
        self.csv_file = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=(("CSV files", "*.csv"), ("All files", "*.*")))
        if not self.csv_file:
            mb.showerror("Save Error", "No file selected for saving.")
            self.master.destroy()
            return

        # Get list of images
        self.image_files = [os.path.join(self.image_folder, f) for f in os.listdir(self.image_folder) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp'))]
        if not self.image_files:
            mb.showerror("Image Error", "No images found in the selected folder.")
            self.master.destroy()
            return

        self.index = 0

        # Set a fixed window size (e.g., 1000x600 pixels)
        self.master.geometry("1000x600")
        self.master.resizable(True, True)  # Make the window resizable
        
        # Bind the close event to save history
        self.master.protocol("WM_DELETE_WINDOW", self.on_closing)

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
        self.index_label = tk.Label(master, text=f"Image: {self.index + 1}/{len(self.image_files)}")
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

        self.skip_button = tk.Button(button_frame, text="Skip Image", command=self.skip_current_image)
        self.skip_button.grid(row=0, column=2, padx=10)

        self.exit_button = tk.Button(button_frame, text="Exit", command=self.exit_program)
        self.exit_button.grid(row=0, column=3, padx=10)

        # Display the first image
        self.display_image()

    def get_labels_from_user(self):
        while True:
            label = simpledialog.askstring("Label Entry", "Enter the label name (or leave blank to finish):")
            
            if label:
                self.label_list.append(label)
                add_more = mb.askyesno("Add More?", "Do you want to add another label?")
                
                if not add_more:
                    break
            else:
                break

        # If no labels are provided, show an error and restart the process
        if not self.label_list:
            mb.showerror("Error", "You must provide at least one label.")
            self.get_labels_from_user()  # Restart the process if no labels

    # def display_image(self):
    #     if self.index < len(self.image_files):
    #         img_path = self.image_files[self.index]
    #         img = Image.open(img_path)
    #         if img.height > 500 or img.width > 500:
    #             img = img.resize((500, 500))
    #         img_tk = ImageTk.PhotoImage(img)
    #         self.image_label.config(image=img_tk)
    #         self.image_label.image = img_tk
    #     else:
    #         mb.showinfo("End", "No more images.")

    def display_image(self):
        if self.index < len(self.image_files):
            img_path = self.image_files[self.index]

            # Check if the current image is already in the dataframe
            if img_path in self.df['image_path'].values:
                # If the image is already in the DataFrame, load the existing labels
                existing_row = self.df[self.df['image_path'] == img_path].iloc[0]
                for label in self.label_vars:
                    self.label_vars[label].set(existing_row[label])
            else:
                # If the image is not in the DataFrame, clear the label fields
                for label in self.label_vars:
                    self.label_vars[label].set("")

            # Display the image
            img = Image.open(img_path)
            if img.height > 500 or img.width > 500:
                img = img.resize((500, 500))
            img_tk = ImageTk.PhotoImage(img)
            self.image_label.config(image=img_tk)
            self.image_label.image = img_tk
        else:
            mb.showinfo("End", "No more images.")


    def save_and_next(self):
        # Save the labels for the current image
        img_path = self.image_files[self.index]
        row = {'image_path': img_path}
        for label in self.label_vars:
            row[label] = self.label_vars[label].get()

        # Convert row to a DataFrame and append to self.df using pd.concat
        row_df = pd.DataFrame([row])
        self.df = pd.concat([self.df, row_df], ignore_index=True)
        self.save_csv()

        # Move to the next image
        if self.index < len(self.image_files) - 1:
            self.index += 1
            self.display_image()
        else:
            mb.showinfo("Completed", "All images have been labeled.")

    def show_prev_image(self):
        if self.index > 0:
            self.index -= 1
            self.display_image()

    def skip_current_image(self):
        # Skip the current image without saving
        if self.index < len(self.image_files) - 1:
            self.index += 1
            self.display_image()
        else:
            mb.showinfo("End", "No more images to skip.")

    def save_csv(self):
        self.df.to_csv(self.csv_file, index=False)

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
        # Save the labels for the current image
        img_path = self.image_files[self.index]
        row = {'image_path': img_path}
        for label in self.label_vars:
            row[label] = self.label_vars[label].get()

        # Convert row to a DataFrame and append to self.df using pd.concat
        row_df = pd.DataFrame([row])
        self.df = pd.concat([self.df, row_df], ignore_index=True)
        self.save_csv()
        self.save_history()
        self.master.quit()

    def on_closing(self):
        # Save current progress before exiting
        self.save_csv()
        # Save the history before closing the window
        self.save_history()
        self.master.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = LabelCreator(root)
    root.mainloop()
