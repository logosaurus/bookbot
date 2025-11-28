from stats import count_words
from stats import count_characters
from stats import list_of_dict
import sys


def get_book_text(path): 
    with open(path) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) != 2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)
    path = sys.argv[1]


    text = get_book_text(path)
    num_of_words = count_words(text)
    dic_of_chars = count_characters(text)
    sorted_dic = list_of_dict(dic_of_chars)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print(f"Found {num_of_words} total words")
    print("--------- Character Count -------")
    for item in sorted_dic:
        print(item)
    print("============= END ===============")
main()