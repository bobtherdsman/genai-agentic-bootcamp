# Practice collections and functions

from typing import List, Dict

def average(numbers: List[float]) -> float:
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)

def count_words(text: str) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

if __name__ == "__main__":
    nums = [10, 20, 30, 40]
    print("Average:", average(nums))

    sample = "ai agentic ai python python genai"
    print("Word counts:", count_words(sample))