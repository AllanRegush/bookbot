def word_count(text):
	return len(text.split())

def char_count(text):
	count = {}
	for ch in text:
		ch = ch.lower()
		if ch.isalpha():
			count[ch] = count.get(ch, 0) + 1
	return count


def sort_dict(table):
	result = []
	for item in table:
		result.append({"char": item, "num": table[item]})
	result.sort(reverse=True, key=lambda x: x["num"])
	return result
