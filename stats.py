def get_num_words(filepath):
	with open (filepath) as f:
		file_contents = f.read()
		#print(file_contents)
		word_count = len(file_contents.split())
		#print(f'Found {word_count} total words.')
		return (f'Found {word_count} total words.')

#get_book_text('books/frankenstein.txt')

# function counts number of times a character, space or symbol appears
def get_number_character_appears(filepath):
	char_count = {}
	with open (filepath) as f:
		file_contents = f.read()
		for char in file_contents.lower():
			if char in char_count:
				char_count[char] += 1
			else:
				char_count[char] = 1


	return char_count
	#print(char_count)

#get_number_character_appears('books/frankenstein.txt')

# sort the dictionary by value
def sort_dict_by_value(d):
	sorted_dict = {}
	sorted_keys = sorted(d, key=d.get, reverse=True)
	for w in sorted_keys:
		#print(f'w in sorted_keys: {w}')
		sorted_dict[w] = d[w]
	#print(sorted_dict)
	for k, v in sorted_dict.items():
		if (k.isalpha()):
			print(f"{k}: {v}")


#sort_dict_by_value(get_number_character_appears('books/frankenstein.txt'))

#print(sorted_dict)

