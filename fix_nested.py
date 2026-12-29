import os
import shutil

hiremeai = r'C:\Users\acer\padho_with_om\week2\hiremeai'
backend_dir = os.path.join(hiremeai, 'backend')
nested_backend = os.path.join(backend_dir, 'backend')

print("Fixing nested backend structure...")
print("=" * 60)

# Check if nested backend exists
if os.path.isdir(nested_backend):
    print("Found nested backend directory")

    # Copy main.py from nested to correct location
    nested_main = os.path.join(nested_backend, 'main.py')
    correct_main = os.path.join(backend_dir, 'main.py')

    if os.path.exists(nested_main):
        print("Copying main.py from nested to correct location...")
        shutil.copy2(nested_main, correct_main)
        print("Copied main.py to correct location")
    else:
        print("main.py not found in nested backend")

    # Remove the entire nested backend folder
    print("Removing nested backend folder...")
    shutil.rmtree(nested_backend)
    print("Removed nested backend folder")

    # Verify the fix
    print("Structure verification:")
    print("backend/main.py exists:", os.path.exists(correct_main))
    print("backend/backend/ exists:", os.path.isdir(nested_backend))

    print("\nStructure fixed successfully!")
    print("You can now run: python main.py from backend/ directory")
else:
    print("No nested backend directory found - structure is already correct")
