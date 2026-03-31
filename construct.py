import sys, os, site

def main() -> None:
    
    if sys.prefix != sys.base_prefix:
        env_name = os.path.basename(sys.prefix)
        print(sys.path)
        print("\nMATRIX STATUS: Welcome to the construct\n"
              f"\nCurrent Python: {sys.executable}\n"
              f"Virtual Environnement: {env_name}\n"
              f"Environnement Path: {sys.prefix}\n"
              "\nSUCCESS: You're in an isolated environment!\n"
              "Safe to install packages without affecting the global system\n"
              "\nPackage installation path:\n"
              "")
    else:
        print("\nMATRIX STATUS: You're still plugged in\n"
             f"\nCurrent Python: {sys.executable}\n"
             "Virtual Environment: None detected\n"
             "\nWARNING: You're in the global environment!\n"
             "The machines can see everything you install.\n"
             "\nTo enter the construct, run:\n"
             "python3 -m venv matrix_env\n"
             "source matrix_env/bin/activate # On Unix\n"
             "matrix_env\n"
             "Scripts\n"
             "activate # On Windows\n"
             "\nThen run this program again.")


if __name__ == '__main__':
    main()

    

