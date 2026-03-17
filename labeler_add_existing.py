import os
import pandas as pd
from tkinter import Tk, filedialog, messagebox, Label, Button, Entry, PhotoImage
from PIL import Image, ImageTk

class ImageLabeler:
    def __init__(self, master):
        self.master = master
        self.master.title("Image Labeler")
        self.master.geometry("800x600")
        
        self.image_folder = ""
        self.existing_csv_path = ""
        self.df = None
        self.image_paths = []
        self.current_image_index = 0

        # Label Entries
        self.label_entries = {}

        # GUI elements for Home Screen
        self.label = Label(master, text="Select an Option", font=("Arial", 16))
        self.label.pack(pady=20)

        self.button_add_new = Button(master, text="Add New Images to Existing CSV", command=self.add_new_values)
        self.button_add_new.pack(pady=10)

        self.button_exit = Button(master, text="Exit", command=master.quit)
        self.button_exit.pack(pady=10)

    def ask_directory(self):
        """Prompt user to select a folder."""
        folder_selected = filedialog.askdirectory()
        return folder_selected

    def ask_file_path(self):
        """Prompt user to select a file."""
        file_selected = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        return file_selected

    def add_new_values(self):
        """Add new images and values to an existing CSV."""
        # Step 1: Ask for image folder
        self.image_folder = self.ask_directory()
        if not self.image_folder:
            messagebox.showerror("Error", "No folder selected!")
            return

        # Step 2: Ask for existing CSV
        self.existing_csv_path = self.ask_file_path()
        if not self.existing_csv_path:
            messagebox.showerror("Error", "No CSV file selected!")
            return

        # Load existing CSV
        try:
            self.df = pd.read_csv(self.existing_csv_path)
        except Exception as e:
            messagebox.showerror("Error", f"Error loading CSV: {e}")
            return

        # Step 3: Get image paths from folder
        self.image_paths = [os.path.join(self.image_folder, f) for f in os.listdir(self.image_folder) if f.endswith(('.png', '.jpg', '.jpeg'))]

        if len(self.image_paths) == 0:
            messagebox.showinfo("Info", "No images found in the selected folder!")
            return

        # Start the label editing process
        self.start_labeling()

    def start_labeling(self):
        """Start the labeling process for the images."""
        self.clear_screen()

        # Display the first image
        self.show_image()

        # Label fields
        label_names = ['Label1', 'Label2', 'Label3', 'Label4']
        self.label_entries = {}

        for idx, label_name in enumerate(label_names):
            lbl = Label(self.master, text=label_name)
            lbl.pack()
            entry = Entry(self.master)
            entry.pack()
            self.label_entries[label_name] = entry

        # Navigation buttons
        self.button_save = Button(self.master, text="Save and Next", command=self.save_and_next)
        self.button_save.pack(pady=10)

        self.button_skip = Button(self.master, text="Skip Image", command=self.skip_image)
        self.button_skip.pack(pady=10)

        self.button_previous = Button(self.master, text="Previous Image", command=self.previous_image)
        self.button_previous.pack(pady=10)

        self.button_exit = Button(self.master, text="Exit", command=self.exit_program)
        self.button_exit.pack(pady=10)

    def clear_screen(self):
        """Clear all widgets from the screen."""
        for widget in self.master.winfo_children():
            widget.pack_forget()

    def show_image(self):
        """Display the current image."""
        image_path = self.image_paths[self.current_image_index]
        img = Image.open(image_path)
        if img.height > 500 or img.width > 500:
            img = img.resize((500, 500))
        img = ImageTk.PhotoImage(img)
        
        self.image_label = Label(self.master, image=img)
        self.image_label.image = img
        self.image_label.pack(pady=10)

    def save_and_next(self):
        """Save current image's labels and move to next image."""
        # Collect label data
        label_data = {key: entry.get() for key, entry in self.label_entries.items()}
        image_path = self.image_paths[self.current_image_index]

        # Append the data to the existing DataFrame
        new_row = {"image_path": image_path, **label_data}
        self.df = pd.concat([self.df, pd.DataFrame([new_row])], ignore_index=True)

        # Move to the next image
        self.current_image_index += 1
        if self.current_image_index < len(self.image_paths):
            self.show_image()
            self.clear_label_fields()
        else:
            messagebox.showinfo("Info", "No more images!")
            self.save_csv()

    def clear_label_fields(self):
        """Clear the text fields for the labels."""
        for entry in self.label_entries.values():
            entry.delete(0, 'end')

    def skip_image(self):
        """Skip the current image."""
        self.current_image_index += 1
        if self.current_image_index < len(self.image_paths):
            self.show_image()
            self.clear_label_fields()
        else:
            messagebox.showinfo("Info", "No more images!")
            self.save_csv()

    def previous_image(self):
        """Go back to the previous image."""
        if self.current_image_index > 0:
            self.current_image_index -= 1
            self.show_image()
            self.clear_label_fields()
        else:
            messagebox.showinfo("Info", "This is the first image.")

    def exit_program(self):
        """Save the CSV and exit the program."""
        self.save_csv()
        self.master.quit()

    def save_csv(self):
        """Save the updated DataFrame back to the CSV file."""
        self.df.to_csv(self.existing_csv_path, index=False)
        messagebox.showinfo("Info", "CSV saved successfully!")

# Run the program
if __name__ == "__main__":
    root = Tk()
    app = ImageLabeler(root)
    root.mainloop()
