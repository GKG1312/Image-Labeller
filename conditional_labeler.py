import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import pandas as pd
import os

class LabelEditor:
    def __init__(self, master, csv_file):
        self.master = master
        self.master.title("Image Label Editor")

        # Set a fixed window size (e.g., 1000x600 pixels)
        self.master.geometry("1000x600")
        self.master.resizable(False, False)  # Make the window non-resizable

        # Load CSV and filter rows where label2 == 1
        self.csv_file = csv_file
        self.df = pd.read_csv(csv_file)
        self.filtered_df = self.df[self.df['label_Occlusion'] == 1]
        self.indices = self.filtered_df.index.tolist()
        self.current_index = 0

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
        self.index_label = tk.Label(master, text=f"Image: {self.current_index + 1}/{len(self.indices)} @ original index: {self.indices[self.current_index]}")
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
        self.prev_button.grid(row=0, column=0, padx=20)

        self.save_button = tk.Button(button_frame, text="Save & Next", command=self.save_and_next)
        self.save_button.grid(row=0, column=1, padx=20)

        self.exit_button = tk.Button(button_frame, text="Exit", command=self.exit_program)
        self.exit_button.grid(row=0, column=2, padx=20)

        # Display the first image
        self.display_image()

    def display_image(self):
        img_path = self.df.at[self.indices[self.current_index], 'input_path']
        img = Image.open(img_path)
        if img.height>500 or img.width>500:
            img = img.resize((500, 500))
        img_tk = ImageTk.PhotoImage(img)
        self.image_label.config(image=img_tk)
        self.image_label.image = img_tk

        # Update labels
        for col in self.df.columns[1:]:
            self.label_vars[col].set(self.df.at[self.indices[self.current_index], col])
        
        # Update the image index display
        self.index_label.config(text=f"Image: {self.current_index + 1}/{len(self.indices)} @ original index: {self.indices[self.current_index]}")

    def save_and_next(self):
        # Save the current labels back to the DataFrame with original dtype
        for col in self.df.columns[1:]:
            original_dtype = self.df[col].dtype
            self.df.at[self.indices[self.current_index], col] = original_dtype.type(self.label_vars[col].get())
        
        # Save the DataFrame to the original CSV
        self.df.to_csv(self.csv_file, index=False)

        # Move to the next image
        self.current_index += 1
        if self.current_index < len(self.indices):
            self.display_image()
        else:
            self.current_index -= 1

    def show_prev_image(self):
        if self.current_index > 0:
            self.current_index -= 1
            self.display_image()

    def exit_program(self):
        # Save current progress before exiting
        for col in self.df.columns[1:]:
            original_dtype = self.df[col].dtype
            self.df.at[self.indices[self.current_index], col] = original_dtype.type(self.label_vars[col].get())
        self.df.to_csv(self.csv_file, index=False)
        self.master.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = LabelEditor(root, "training_data.csv")
    root.mainloop()
