import os
import shutil
from datetime import datetime
 
 
def main():
    print("📁 Welcome to File Organizer!\n")
 
    option = input("Sort by (t)ype or (d)ate? ").strip().lower()
    folder = input("Enter the folder path to organize: ").strip()
 
    count = 0
    files = get_files(folder)
 
    for file in files:
        full_path = os.path.join(folder, file)
 
        if option == "t":
            category = categorize(file)
        else:
            category = categorize_by_date(full_path)
 
        move_file(folder, file, category)
        count += 1
 
    print(f"\n✅ Done! Organized {count} file(s) in '{folder}'.")
 
 
def get_files(folder):
    """Return a list of filenames in `folder`, skipping subfolders."""
    files = []
    for entry in os.listdir(folder):
        full_path = os.path.join(folder, entry)
        if os.path.isfile(full_path):
            files.append(entry)
    return files
 
 
def categorize(filename):
    """Return a category name based on the file's extension."""
    _, extension = os.path.splitext(filename)
 
    if extension in (".jpg", ".png", ".gif"):
        return "Images"
    elif extension in (".pdf", ".docx", ".txt"):
        return "Documents"
    else:
        return "Other"
 
 
def categorize_by_date(filepath):
    """Return a 'YYYY-MM' category name based on last modified date."""
    timestamp = os.path.getmtime(filepath)
    modified_date = datetime.fromtimestamp(timestamp)
    return modified_date.strftime("%Y-%m")
 
 
def move_file(folder, filename, category):
    """Move a single file from `folder` into a `category` subfolder."""
    dest_folder = os.path.join(folder, category)
    os.makedirs(dest_folder, exist_ok=True)
 
    source = os.path.join(folder, filename)
    destination = os.path.join(dest_folder, filename)
 
    shutil.move(source, destination)
 
 
if __name__ == "__main__":
    main()