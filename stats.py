def word_count(text):
	return len(text.split())

def char_count(text):
	count = {}
	for i in text:
		i = i.lower()
		if i in count:
			count[i] += 1
		else:
			count[i] = 1
	return count

def sort_dict(table):
	result = []
	for item in table:
		result.append({"char": item, "num": table[item]})
	result.sort(reverse=True, key=lambda x: x["num"])
	return result
		