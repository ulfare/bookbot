import sys
from stats import get_num_words, get_number_character_appears, sort_dict_by_value
print(f"Usage: python3 {sys.argv[0]} <path_to_book>")
if len(sys.argv) != 2:
    sys.exit(1)
print(f"Analyzing book found at {sys.argv[1]}...")
print('-'* 12 + ' Word Count ' + '-'* 12)
print(get_num_words(sys.argv[1]))   
print('-'* 9 + ' Character Count ' + '-'* 9)
sort_dict_by_value(get_number_character_appears(sys.argv[1]))
print('=' * 13 + ' END ' + '=' * 13)

