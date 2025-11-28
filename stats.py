
def count_words(text): 
    list_of_words = text.split()
    count = 0
    for word in list_of_words:
        count += 1 
    return count


def count_characters(text):
    lower_case = text.lower()
    char_count = {}
    for char in lower_case: 
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count


def list_of_dict(dict):
    sorted_items = sorted(dict.items(), key=lambda item: item[1], reverse=True)
    sorted_list = []
    for char, count in sorted_items:
        if char.isalpha():
            sorted_list.append(f"{char}: {count}")
    return sorted_list