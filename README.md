# Image Format Converter

A simple and efficient Python CLI tool to batch-convert images from a source directory into a specified target format (e.g., JPEG, PNG, WEBP) and save them to a destination folder.

---

## Features

* **Batch Processing:** Converts all images inside a specified source directory.
* **Auto-Directory Creation:** Automatically creates the destination folder if it doesn't already exist.
* **Flexible Formatting:** Dynamically changes image extensions based on user input.

---

## Prerequisites

Before running the script, ensure you have Python 3 and the **Pillow** library installed.

```bash
pip install Pillow
```

Usage
-----

You can run the script from your terminal by invoking python3, followed by the script name and **three required arguments**:

```bash
python3 <script_name>.py <source_folder/> <destination_folder/> <target_format>
```

### Required Arguments:

1.  **source\_folder/**: The path to the directory containing the images you want to convert. _Note: Ensure your path ends with a trailing slash (/)._
    
2.  **destination\_folder/**: The path where the converted images will be saved. If this folder doesn't exist, the script will automatically create it.
    
3.  **target\_format**: The desired output extension/format (e.g., png, jpeg, webp).
    

Examples
--------

### Example 1: Converting JPGs to PNG

If your script is named convert.py, your raw images are in a folder named input\_images/, and you want to save the new PNG files into a folder named output\_images/:

```bash
python3 convert.py input_images/ output_images/ png
```

### Example 2: Converting Images to WebP for Web Optimization

python3 convert.py gallery/ assets/ webp

To convert images from a gallery/ folder into webp format inside an assets/ folder:

```bash
python3 convert.py gallery/ assets/ webp
```

Project Structure Example
-------------------------

For the script to resolve paths correctly, your directory structure will look something like this before running the command:

```plain
├── convert.py
├── input_images/
│   ├── photo1.jpg
│   └── photo2.jpg
└── output_images/       # (Will be automatically created if it doesn't exist)
```

⚠️ **Important Note:** Make sure your source and destination paths include the trailing slash (e.g., input\_images/ instead of input\_images), as the script directly concatenates the folder string with the filename.
