def sort_on(items):
    return items["num"]

def get_num_words(book_text):
    list_words = book_text.split()
    return f"Found {len(list_words)} total words"

def get_formatted_dict_letter_count(book_text):
    list_words = book_text.split()
    freq_dict = {}
    for word in list_words:
        for character in word:
            lower_char = character.lower()
            if lower_char not in freq_dict:
                freq_dict[lower_char] = 1
            else:
                freq_dict[lower_char] += 1

    format_list_dict = []
    for char, num in freq_dict.items():
        if char.isalpha():
            new_dict = {"char": char, "num": num}
            format_list_dict.append(new_dict)

    format_list_dict.sort(reverse=True, key=sort_on)
    
    return format_list_dict

