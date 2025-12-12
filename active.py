import os
import platform

def shutdown():
    system_name = platform.system()
    
    if system_name == "Windows":
        os.system("shutdown /s /t 0")
    elif system_name == "Linux" or system_name == "Darwin":  # Darwin is macOS
        os.system("sudo shutdown -h now")
    else:
        print("Unsupported operating system")

# Call the function
shutdown()
