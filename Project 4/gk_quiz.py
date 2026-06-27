# Project 4: Decision Engine - General Knowledge Quiz
def main():
    # State Initialization / Score Vault
    score = 0
    
    print("=== Welcome to DecodeLabs Python Decision Engine ===")
    print("Answer the following 3 questions to evaluate system control flow.")
    print("-" * 50)
    
    # --- QUESTION BLOCK 1 ---
    print("Question 1: What is the capital of France?")
    q1_input = input("Your Answer: ")
    # Data Normalization Pipeline: Whitespace removal + lowercase transformation
    q1_sanitized = q1_input.strip().lower()
    
    if q1_sanitized == "paris":
        print("✅ Correct Answer! Route: Success Path.")
        score += 1
    else:
        print("❌ Incorrect. Reference answer was: Paris.")
        
    print("-" * 30)

    # --- QUESTION BLOCK 2 ---
    print("Question 2: Which planet is known as the Red Planet?")
    q2_input = input("Your Answer: ")
    q2_sanitized = q2_input.strip().lower()
    
    if q2_sanitized == "mars":
        print("✅ Correct Answer! Route: Success Path.")
        score += 1
    else:
        print("❌ Incorrect. Reference answer was: Mars.")
        
    print("-" * 30)

    # --- QUESTION BLOCK 3 ---
    print("Question 3: What is the largest ocean on Earth?")
    q3_input = input("Your Answer: ")
    q3_sanitized = q3_input.strip().lower()
    
    if q3_sanitized == "pacific" or "pacific ocean" in q3_sanitized:
        print("✅ Correct Answer! Route: Success Path.")
        score += 1
    else:
        print("❌ Incorrect. Reference answer was: Pacific Ocean.")

    # --- FINAL SYSTEM OUTPUT ---
    print("=" * 50)
    # Dynamic runtime evaluation output layer using alignment syntax
    print(f"EVALUATION COMPLETE. Final Score: {score:>2} /  3")
    print("==================================================")

if __name__ == "__main__":
    main()