# Practice control flow: conditions and loops

def grade_message(score: int) -> str:
    if score >= 90:
        return "Excellent"
    elif score >= 75:
        return "Good"
    elif score >= 60:
        return "Passing"
    else:
        return "Needs improvement"

def countdown(n: int) -> None:
    while n > 0:
        print(n)
        n -= 1
    print("Lift off!")

if __name__ == "__main__":
    score = int(input("Enter a score (0-100): "))
    print("Result:", grade_message(score))
    countdown(5)