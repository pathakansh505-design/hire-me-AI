import os

# Check if .env exists in the backend directory
hiremeai = r'C:\Users\acer\padho_with_om\week2\hiremeai'
backend_dir = os.path.join(hiremeai, 'backend')
env_path = os.path.join(backend_dir, '.env')

print("Checking .env file status:")
print("=" * 50)

if os.path.exists(env_path):
    print("OK .env file found at: " + env_path)
    print()
    with open(env_path, 'r') as f:
        content = f.read()
    print(".env FILE CONTENTS:")
    print("-" * 30)
    print(content)
    print("-" * 30)

    # Check if GROQ_API_KEY is present
    if 'GROQ_API_KEY' in content:
        print("OK GROQ_API_KEY is present in the .env file")
    else:
        print("WARNING GROQ_API_KEY not found in .env file")
else:
    print("XX .env file NOT found at: " + env_path)
    print("Available files in backend directory:")
    files = os.listdir(backend_dir)
    for f in files:
        print("  - " + f)
