import subprocess
import os

print("=== KEYLOGGER EDUCATIONAL TOOL ===")
print("1. Start Keylogger")
print("2. Analyze Log")
print("3. Exit")

choice = input("\nChoice enter karo (1/2/3): ")

if choice == "1":
    os.system("python keylogger_demo.py")
elif choice == "2":
    if os.path.exists("keylog.txt"):
        os.system("python analyze_log.py")
    else:
        print("Log file nahi mili! Pehle keylogger run karo.")
elif choice == "3":
    print("Bye!")
else:
    print("Invalid choice!")
