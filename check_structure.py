import os

hiremeai = r'C:\Users\acer\padho_with_om\week2\hiremeai'

print("Searching for main.py files:")
print("=" * 50)

for root, dirs, files in os.walk(hiremeai):
    for f in files:
        if f == 'main.py':
            fpath = os.path.join(root, f)
            print("Found: " + fpath)

print()
print("Checking backend directory structure:")
print("-" * 30)

backend_dir = os.path.join(hiremeai, 'backend')
if os.path.isdir(backend_dir):
    for item in os.listdir(backend_dir):
        item_path = os.path.join(backend_dir, item)
        if os.path.isdir(item_path):
            print("Directory: " + item)
            for sub_item in os.listdir(item_path):
                if sub_item == 'main.py':
                    print("  Found main.py in: " + os.path.join(item_path, sub_item))
        else:
            if item == 'main.py':
                print("Found main.py (file) in backend root")