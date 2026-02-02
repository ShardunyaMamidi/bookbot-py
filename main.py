import sys
from stats import get_formatted_dict_letter_count, get_num_words

def get_book_test(filepath):
    with open(f"{filepath}") as f:
        data = f.read()
    return data

def displayUI(filepath, book_content):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"{get_num_words(book_content)}")
    print("--------- Character Count -------")

    list_dict = get_formatted_dict_letter_count(book_content)
    for letter_dict in list_dict:
        print(f"{letter_dict["char"]}: {letter_dict["num"]}")
    
    print("============= END ===============")


def main():
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_content = get_book_test(filepath)

    displayUI(filepath, book_content)

main()