# File I/O practice

from pathlib import Path

def summarize_file(path: str) -> str:
    p = Path(path)
    if not p.exists():
        return f"File not found: {path}"

    text = p.read_text(encoding="utf-8")
    lines = text.splitlines()
    num_lines = len(lines)
    num_chars = len(text)
    return f"{path}: {num_lines} lines, {num_chars} characters"

if __name__ == "__main__":
    input_path = "sample_input.txt"
    Path(input_path).write_text("This is a sample file.\nWith two lines.", encoding="utf-8")

    summary = summarize_file(input_path)
    print(summary)

    Path("summary.txt").write_text(summary, encoding="utf-8")
    print("Summary written to summary.txt")