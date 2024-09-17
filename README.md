# Image Labeler 
![Screenshot 2024-09-16 121826](https://github.com/user-attachments/assets/504748ef-906e-4ec2-bc4c-4ac393cc000b)
## Project Description

The **Image Labeler** is a graphical user interface (GUI) tool built using Python's `Tkinter` library that helps users label images in a folder and store those labels in a CSV file. The tool offers a flexible labeling interface, where users can either create new labels or edit labels based on an existing CSV file. 
<!-- The main features include:

- Custom label entry by the user
- Editing labels based on an existing CSV file
- Navigation through images (previous/next)
- Option to skip labeling certain images
- Saving the labeled data to a CSV file
- Tracking labeling history with timestamps
- Handling image and file-related errors  -->

The project ensures a user-friendly experience with features like dynamic label creation, history tracking, and robust error handling.

**The current project only supports labelling for image classification task.**

---

## Features

1. **Home Screen Options**: Choose between creating new labels or editing labels from an existing CSV file.
2. **Custom Labels**: Define your own labels dynamically before starting the labeling process.
3. **Edit Existing Labels**: Load and edit labels from an existing CSV file if the images have already been partially labeled.
4. **Skip/Delete Images**: Skip images that you do not want to label.
5. **Save Progress**: Save the labeled data incrementally, ensuring that no data is lost.
6. **History Tracking**: Keep track of when and what image has been labeled in an external file.
7. **Responsive Design**: Resizes and fits images into a fixed frame.
8. **CSV Export**: Outputs the labeled images and their corresponding labels into a CSV file.

---

## Project Structure

- **home.py**: The script which start the GUI.
- **labeler_csv_select.py**: The main script that runs the labeling application for existing CSV.
- **labeler_folder_select.py**: The main script that runs the labeling application for creating new CSV.
- **edit_history.csv**: A file where the edit history is stored, with timestamps.
- **README.md**: The documentation of the project (this file).

---

## Requirements

```bash
numpy=1.26.4
pandas=2.2.2
pillow=10.4.0
```

## How to Use

### Step 1: Start the Application
To start the labeling tool, simply run the home.py file:

```bash
python home.py
```
This will launch the GUI.

### Step 2: Home Page
When the application starts, you will be greeted with the Home Screen. You have two options:

1. #### **Work with Existing CSV**
 Choose this option if you already have a CSV file with some labels and want to edit them. The CSV should contain complete image path as `input_path` being the column name and the labels column.

- The tool will load the existing data, and any previously labeled images will have their labels displayed in the input fields.

- If an image has not been labeled yet, the label fields will be empty by default, allowing you to start from scratch for that image.

2. #### **Create New CSV**
Choose this option if you want to start labeling from scratch and create a new CSV file.

- **Select Image Folder**: It will prompt you to select a folder containing the images you want to label. Use the file dialog to choose the folder with your images.

- **For New CSV: Define Labels**: If you're creating a new CSV
  - Enter a label name in the prompt.
  - You will be asked if you want to add more labels. If yes, you can continue adding more.
  - Once you are done, your labels will be saved and used as columns in the CSV file.

- **Save CSV File**: You will be prompted to choose a location to save your CSV file (for new CSVs). For existing CSVs, your edits will be saved to the same file. This file will store your image paths along with the labels you provide.

### Step 3: Image Labeling
Once the setup is complete you will be prompted to a resizable window with following features:

- **Image Preview**: The selected image will be displayed on the left side of the window. If image size is too large it will be resized to `500x500` pixels.

- **Label Entry**: You will see empty input fields corresponding to your custom labels on the right (for new images) or the pre-filled labels (for existing images).

- **Navigating Images**: You can navigate between images using the Previous and Save & Next buttons.
  - Save & Next will save the current labels to the CSV and move to the next image for existing CSV.
  - When creating new CSV, it will add the current image path with label to the newly created CSV.

- **Skip/Delete Image**:This will move to the next image without adding the current image to the CSV.
  - For existing CSV, the `Delete` option removes the details from the CSV
  - For New CSV, `Skip` option moves to next image without addding that image to new CSV.

- **Exit**: This option is to close the editoe window.

### Step 4: Exiting the Program
- To exit, use the `Exit` button. This will save the CSV file with all the labeled images up to the current point and close the application.

- Every time you save and exit the program, a history file (edit_history.csv) is updated with the following details:
  * Date | Time | CSV Filename | Filepath of the saved CSV | Index of the last labeled image

## Error Handling

1. **No Folder Selected**: If no image folder is selected, an error message will be shown, and the application will close.

2. **No Images in Folder**: If the selected folder does not contain any valid image files (.png, .jpg, .jpeg, .bmp), an error message will be shown, and the application will close.

3. **No Labels Provided**: If no labels are provided, the application will prompt the user again for at least one label.

4. **File Not Found**: If any image file is missing, an error message will pop up, allowing you to continue labeling other images.

5. **Missing CSV File**: If you try to load an existing CSV that is not found, an error message will be displayed.

<!-- ## File Structure
Here is an overview of the main project files:

```bash
Copy code
Image-labeler/
│
├── labeler_folder_select.py    # Main application script
├── edit_history.csv            # Auto-generated file with the history of edits
├── README.md                   # Project documentation
``` -->

## Future Enhancements

- **Automated labeling suggestions**: Use machine learning models to pre-label certain images.
- **Batch label editing**: Edit multiple images at once.
- **Support for more file types**: Add support for different image formats.
- **Undo Last Action**: Add an option to undo the last labeling action.
