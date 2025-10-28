import sys
from stats import word_count, char_count, sort_dict

def get_book_text(filepath):
	with open(filepath) as f:
		return f.read()


def main(args):
	
	if len(args) < 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
		
	data = args[1]
	print("============ BOOKBOT ============")
	print(f"analyzing book found {data}...")
	text = get_book_text(data)
	wc = word_count(text)
	r = char_count(text)
	print("----------- Word Count ----------")
	print(f"Found {wc} total words")
	print("--------- Character Count -------")
	for item in sort_dict(r):
		if item["char"].isalpha():
			print(f"{item["char"]}: {item["num"]}")
		
	print("============= END ===============")

main(sys.argv)
