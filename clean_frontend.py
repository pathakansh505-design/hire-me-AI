import os
import shutil

# Define paths
hiremeai_dir = r'C:\Users\acer\padho_with_om\week2\hiremeai'
frontend_dir = os.path.join(hiremeai_dir, 'frontend')

# Remove existing frontend directory if present
if os.path.exists(frontend_dir):
    print(f"Removing existing frontend directory: {frontend_dir}")
    shutil.rmtree(frontend_dir)
    print("Removed successfully")

# Create fresh frontend directory
print(f"Creating frontend directory: {frontend_dir}")
os.makedirs(frontend_dir, exist_ok=True)
print("Created successfully")

# Verify directory was created
files = os.listdir(frontend_dir)
print(f"Files in frontend directory: {files}")

# Return success
print(f"\n✅ Frontend directory ready at: {frontend_dir}")
print("Now I can create the HTML, CSS, and JS files for you.")