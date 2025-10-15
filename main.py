import json
import random
import sys

# Define paths for question files
import os

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Define absolute paths to question files
path_agil_scrum = os.path.join(script_dir, "agil_metodik_scrum.json")
path_git_github = os.path.join(script_dir, "git_github.json")
path_devops = os.path.join(script_dir, "devOps.json")

# Function to load questions from a file
def load_questions(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list) and all("question" in item and "answer" in item for item in data):
                return data
            else:
                print(f"Error: Unexpected JSON format in {file_path}. Expected a list of objects with 'question' and 'answer' keys.")
                return []
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return []
    except json.JSONDecodeError:
        print(f"Error: Failed to decode JSON from {file_path}.")
        return []

 

# Main program loop
while True:
    # Display menu for selecting question set
    print("Välkommen till Quiz-programmet!")
    print("----------------------------------------")
    print("Välj vilka frågor du vill plugga:")
    print("1. Jag vill plugga Agil metodik och Scrum")
    print("2. Jag vill plugga Git och Github")
    print("3. Jag vill plugga DevOps")
    print("----------------------------------------")

    # Get user choice for question set
    question_set_choice = input("Välj alternativ (1-3) eller 'q' för att avsluta: ")
    print("----------------------------------------")

    if question_set_choice.lower() == 'q':
        break

    # Load questions based on user choice
    questions = []
    if question_set_choice == "1":
        questions = load_questions(path_agil_scrum)
        print(f"Laddat {len(questions)} frågor om Agil metodik och Scrum.")
    elif question_set_choice == "2":
        questions = load_questions(path_git_github)
        print(f"Laddat {len(questions)} frågor om Git och Github.")
    elif question_set_choice == "3":
        questions = load_questions(path_devops)
        print(f"Laddat {len(questions)} frågor om DevOps.")
    else:
        print("Ogiltigt val. Försök igen.")
        continue

    print("----------------------------------------")
    def quiz_loop(questions):
        if not questions:
            print("Inga frågor laddade, återgår till huvudmenyn.")
            return

        # Show instructions once at the beginning
        print("\n" + "="*60)
        print("INSTRUKTIONER:")
        print("="*60)
        print("• Tryck [Mellanslag] + [Enter] för att visa svar")
        print("• Tryck [Mellanslag] + [Enter] igen för nästa fråga")
        print("• Tryck [M] + [Enter] för att gå tillbaka till menyn")
        print("• Tryck [Q] + [Enter] för att avsluta programmet")
        print("="*60)
        input("\nTryck [Enter] för att börja...")

        while True:
            # Start a full pass through all questions in random order
            current_questions = questions[:]
            random.shuffle(current_questions)

            question_number = 0
            for selected in current_questions:
                question_number += 1
                
                # Show question
                print("\n" + "="*60)
                print(f"FRÅGA {question_number}/{len(current_questions)}")
                print("="*60)
                print(f"\n➤ {selected['question']}\n")
                print("-"*60)

                # Wait for spacebar to show answer
                action = input("Tryck [Enter] för att visa svar (M=meny, Q=avsluta): ").strip().lower()
                if action == 'q':
                    sys.exit("\nProgrammet avslutas.")
                if action == 'm':
                    return  # Go back to main menu

                # Show answer
                print("\n" + "="*60)
                print("SVAR:")
                print("="*60)
                print(f"\n➤ {selected['answer']}\n")
                
                # Show keywords if available
                if 'keywords' in selected and isinstance(selected['keywords'], (list, tuple)):
                    try:
                        keywords_str = ", ".join(map(str, selected['keywords']))
                    except Exception:
                        keywords_str = str(selected['keywords'])
                    print(f"\n📌 Nyckelord: {keywords_str}")
                
                print("-"*60)

                # Wait for spacebar to show next question
                action = input("\nTryck [Enter] för nästa fråga (M=meny, Q=avsluta): ").strip().lower()
                if action == 'q':
                    sys.exit("\nProgrammet avslutas.")
                if action == 'm':
                    return  # Go back to main menu

            # Completed one full pass
            print("\n" + "="*60)
            print("🎉 GRATTIS! Du har gått igenom alla frågor en gång!")
            print("="*60)
            print("\nVad vill du göra nu?")
            print("• Tryck [I] + [Enter] för att fortsätta med en ny runda")
            print("• Tryck [Q] + [Enter] för att avsluta")
            print("-"*60)
            
            restart = input("\nDitt val (I/Q): ").strip().lower()
            if restart == 'q':
                print("\nÅtergår till huvudmenyn.")
                return
            elif restart == 'i':
                # Clear screen and show instructions again before new round
                print("\n" * 50)
                print("\n" + "="*60)
                print("INSTRUKTIONER:")
                print("="*60)
                print("• Tryck [Mellanslag] + [Enter] för att visa svar")
                print("• Tryck [Mellanslag] + [Enter] igen för nästa fråga")
                print("• Tryck [M] + [Enter] för att gå tillbaka till menyn")
                print("• Tryck [Q] + [Enter] för att avsluta programmet")
                print("="*60)
                input("\nTryck [Enter] för att börja ny runda...")
                continue
            else:
                print("\nÅtergår till huvudmenyn.")
                return

    quiz_loop(questions)