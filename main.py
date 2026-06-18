import random
import time

choices = ["Rock", "Paper", "Scissors"]

player_score = 0
ai_score = 0

print("🎮 ROCK PAPER SCISSORS vs AI")
print("Type Rock, Paper, Scissors or Quit\n")

while True:
    player = input("Your choice: ").capitalize()

    if player.lower() == "quit":
        print("\n👋 Thanks for playing!")
        break

    if player not in choices:
        print("❌ Invalid choice!")
        continue

    # AI secretly chooses its move
    ai = random.choice(choices)

    print("\nBoth players have made their choices...")
    time.sleep(1)

    print("Rock...")
    time.sleep(0.7)
    print("Paper...")
    time.sleep(0.7)
    print("Scissors...")
    time.sleep(0.7)
    print("SHOOT! ✊✋✌️\n")

    print(f"🧑 You chose: {player}")
    print(f"🤖 AI chose: {ai}")

    if player == ai:
        print("🤝 It's a tie!")
    elif (
        (player == "Rock" and ai == "Scissors") or
        (player == "Paper" and ai == "Rock") or
        (player == "Scissors" and ai == "Paper")
    ):
        print("🎉 You win!")
        player_score += 1
    else:
        print("😎 AI wins!")
        ai_score += 1

    print(f"\n📊 Score")
    print(f"You: {player_score}")
    print(f"AI : {ai_score}")
    print("-" * 30)

print(f"\n🏆 Final Score")
print(f"You: {player_score}")
print(f"AI : {ai_score}")