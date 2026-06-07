import os
import shutil

# Change this to False when you want real moving
SAFE_MODE = False

folder_path = "C:/Users/star/Downloads"

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"],
    "Others": []
}

print("Starting File Organizer...")
print("Target folder:", folder_path)
print("-" * 40)

for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    # Skip folders
    if not os.path.isfile(file_path):
        continue

    file_name, file_extension = os.path.splitext(file)
    file_extension = file_extension.lower()

    moved = False

    for folder_name, extensions in file_types.items():
        if file_extension in extensions:
            target_folder = os.path.join(folder_path, folder_name)
            os.makedirs(target_folder, exist_ok=True)

            try:
                if SAFE_MODE:
                    print(f"[SAFE MODE] Would move: {file} → {folder_name}")
                else:
                    shutil.move(file_path, os.path.join(target_folder, file))
                    print(f"[MOVED] {file} → {folder_name}")

            except Exception as e:
                print(f"[ERROR] Could not move {file}: {e}")

            moved = True
            break

    if not moved:
        other_folder = os.path.join(folder_path, "Others")
        os.makedirs(other_folder, exist_ok=True)

        try:
            if SAFE_MODE:
                print(f"[SAFE MODE] Would move: {file} → Others")
            else:
                shutil.move(file_path, os.path.join(other_folder, file))
                print(f"[MOVED] {file} → Others")

        except Exception as e:
            print(f"[ERROR] Could not move {file}: {e}")

print("-" * 40)
print("Done.")