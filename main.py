from src.password_analyzer import password_analyzer
from src.text_analyzer import text_analyzer
from src.data_manager import security_data_manager

#=== CyberSafe ===

def menu():
    options_menu = [
        "=== CyberSafe ===\n",
        "1. Password Analyzer",
        "2. Text Analyzer",
        "3. Security Data Manager",
        "4. Analysis History",
        "5. About CyberSafe",
        "\n0. Exit"
        ]

    for i in options_menu:
        print(i)

weak = 0
weak_password = [
    1,
    "Weak Password Detected",
    "Password Analyzer",
    "SAFE"
]
weak_text = [
    2, 
    "Weak Text Detected",
    "Text Analyzer",
    "SAFE"
]

security_records = [weak_password, weak_text]

def about_cybersafe():
    about_info = [
        "\n==========================================",
        "       ABOUT CYBERSAFE (v5.0)             ",
        "==========================================",
        "Description: Modular cybersecurity toolkit",
        "designed for password auditing, text risk",
        "analysis, and local security event logging.",
        "\nArchitecture & Tech Stack:",
        "- Language: Python 3.15",
        "- Persistence: JSON & OS File System",
        "- Resilience: Dynamic Exception Handling",
        "\nDeveloper: Leonardo Maldonado Escobedo",
        "GitHub: ://github.com",
        "==========================================\n"
    ]
    for i in about_info:
        print(i)


def options():
    options_fuctions = {
        1: password_analyzer,
        2: text_analyzer,
        3: security_data_manager,
        4: "This feacture is coming soon.",
        5: about_cybersafe,
        0: ""
    }

    return options_fuctions

messages = options() 

while True:
    menu()
    try:
        option = int(input("Which option will you choose?:"))

        if option in range(1, 6):
                if option == 1:
                     messages[option](weak, weak_password)
                elif option == 2:
                      messages[option](weak, weak_text)
                elif option == 3:
                     messages[option](weak, weak_password, weak_text, security_records)
                else:
                    messages[option]()
        elif option == 0:
            break
        else:
            print("That option dosen't exist")

    except ValueError:
         print(f"Error with {e}")
    except Exception as e:  
        print(f"Error with {e}")