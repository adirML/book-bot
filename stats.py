# A file that contains functions for analyzing the text
def count_words(text):
    words = text.split()
    return len(words)

def count_characters(text):
    characters = text.lower()
    character_count = {}
    for character in characters:
        if character in character_count:
            character_count[character] += 1
        else:
            character_count[character] = 1
    return character_count

def sort_char_counts(char_counts):
    # Convert the input dictionary into a list of dictionaries

    char_list = [{"char": char, "num": count} for char, count in char_counts.items()]
    # Define a helper function for sorting

    def get_count(item):
        return item["num"]

    char_list.sort(key=get_count, reverse=True)
    return char_list
    # Sort the list in-place from greatest to least