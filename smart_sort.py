import os

# === CONFIG ===
FOLDER_PATH = r"/mnt/c/Users/macks/Documents/Test(Python)"



def scan_folder():
    print(f"Scanning folder: {FOLDER_PATH}\n")

    # Check if folder exists
    if not os.path.exists(FOLDER_PATH):
        print("Folder not found. Check the path.")
        return
    
    # List files
    files = os.listdir(FOLDER_PATH)
    if not files:
        print("Folder is empty.")
        return
    
    print("Files found:")
    for f in files:
        print(" -", f)

if __name__ == "__main__":
    scan_folder()