import random

def play():
    print("🎮 Welcome to Rock ✊ Paper ✋ Scissors ✌️ Game with Score!")
    print("----------------------------------------------------------")

    options = ["rock", "paper", "scissors"]
    user_score = 0
    computer_score = 0

    while True:
        user_choice = input("Choose (rock / paper / scissors) or type 'exit' to quit: ").strip().lower()
        if user_choice == "exit":
            print("\n👋 Thanks for playing!")
            print(f"Final Score 🧾:")
            print(f"You: {user_score} | Computer: {computer_score}")
            if user_score > computer_score:
                print("🏆 You are the overall winner! Great job 👏")
            elif user_score < computer_score:
                print("💻 Computer wins overall 😅")
            else:
                print("😐 It's a draw overall!")
            break

        if user_choice not in options:
            print("❌ Invalid choice, try again.")
            continue

        computer_choice = random.choice(options)
        print(f"🤖 Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print("😐 It's a draw!")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print("🏆 You won this round!")
            user_score += 1
        else:
            print("💻 Computer won this round!")
            computer_score += 1

        print(f"📊 Current Score → You: {user_score} | Computer: {computer_score}")
        print("----------------------------------------------------------")

if __name__ == "__main__":
    play()