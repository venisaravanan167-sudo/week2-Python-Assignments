
# Word Counter from Text File

try:
    with open("sample.txt", "r") as file:
        content = file.read()

    # Count words
    words = content.split()
    word_count = len(words)

    # Count lines
    line_count = len(content.splitlines())

    # Count characters
    character_count = len(content)

    print("===== WORD COUNTER =====")
    print("Total Words:", word_count)
    print("Total Lines:", line_count)
    print("Total Characters:", character_count)

except FileNotFoundError:
    print("Error: File not found!")

except Exception as e:
    print("An error occurred:", e)
