def has_consonant_count(text, target):

    return sum(1 for l in text.lower() if l not in 'aeiou' and l.isalpha()) == target

print(has_consonant_count("freeCodeCamp Rocks!", 11))
