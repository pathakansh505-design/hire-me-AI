import os
import shutil

hiremeai = r'C:\Users\acer\padho_with_om\week2\hiremeai'
backend_dir = os.path.join(hiremeai, 'backend')
nested_backend = os.path.join(backend_dir, 'backend')

print("Current structure:")
print("=" * 50)

# Check what's in the backend directory
for root, dirs, files in os.walk(backend_dir):
    level = root.replace(backend_dir, '').count(os.sep)
    indent = ' ' * 2 * level
    print(f"{indent}+ {os.path.basename(root)}/")
    subindent = ' ' * 2 * (level + 1)
    for file in files:
        print(f"{subindent}- {file}")

print()

# Check if there's a nested backend folder
if os.path.isdir(nested_backend):
    print("⚠️ Found nested 'backend' directory:")
    print("   " + nested_backend)
    print()
    print("   This is causing the import issue!")
    print()
    print("   The correct structure should be:")
    print("   backend/main.py (directly in backend/)")
    print("   NOT backend/backend/main.py")

    # Ask user if they want to fix it
    print()
    print("Would you like me to fix the structure?")
    print("  1. Keep current structure (may have issues)")
    print("  2. Fix to: backend/main.py directly")

    choice = input("Enter choice (1 or 2): ")
    if choice == '2':
        # Move main.py from backend/backend/ to backend/
        main_py_source = os.path.join(nested_backend, 'main.py')
        main_py_dest = os.path.join(backend_dir, 'main.py')

        if os.path.exists(main_py_source):
            shutil.copy2(main_py_source, main_py_dest)
            print("✅ Copied main.py to backend/")

            # Check for other files in nested backend
            for item in os.listdir(nested_backend):
                item_source = os.path.join(nested_backend, item)
                item_dest = os.path.join(backend_dir, item)
                if os.path.exists(item_dest):
                    os.remove(item_source)
                    print(f"✅ Moved {item} to backend/")
                else:
                    shutil.move(item_source, item_dest)
                    print(f"✅ Moved {item} to backend/")

            # Remove empty nested backend folder
            shutil.rmtree(nested_backend)
            print("✅ Removed empty nested backend folder")
            print()
            print("✅ Structure fixed! Now using: backend/main.py")
        else:
            print("❌ main.py not found in nested backend")
else:
    print("✅ No nested backend directory found - structure is correct")
