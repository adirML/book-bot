# The entry point to our program and any code that doesn't fit elsewhere.
import sys

def get_book_text(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        return file.read()

from stats import count_words

from stats import count_characters

from stats import sort_char_counts

def main():
    import sys

    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1) #Exit with error code 1

    filepath = sys.argv[1]

    print("============= BOOKBOT =============")
    print(f"Analyzing book found at {filepath}...")
    book_text = get_book_text(sys.argv[1])
    num_words = count_words(book_text)
    print("------------ Word Count ------------")
    print(f"Found {num_words} total words.")
    char_count = count_characters(book_text)
    #print(char_count) was here printing ALL the characters
    print("---------- Character Count ----------")
    sorted_char_count = sort_char_counts(char_count)
    for item in sorted_char_count:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")

    print("============= END =============")

main()

