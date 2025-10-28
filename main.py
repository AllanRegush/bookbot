import argparse
from stats import word_count, char_count, sort_dict


def get_book_text(filepath):
	with open(filepath, 'r', encoding='utf-8') as f:
		return f.read()


def main(argv=None):
	parser = argparse.ArgumentParser(prog="bookbot", description="Analyze word and character counts in a book")
	parser.add_argument("path", help="Path to book text file")
	parser.add_argument("-n", "--top", type=int, default=20, help="Number of top characters to show")
	args = parser.parse_args(argv)

	text = get_book_text(args.path)
	wc = word_count(text)
	r = char_count(text)

	print("============ BOOKBOT ============")
	print(f"Analyzing: {args.path}")
	print("----------- Word Count ----------")
	print(f"Found {wc} total words")
	print("--------- Character Count -------")
	for item in sort_dict(r)[: args.top]:
		print(f"{item['char']}: {item['num']}")
	print("============= END ===============")


if __name__ == "__main__":
	main()
