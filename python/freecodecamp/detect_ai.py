def detect_ai(text):
    detected = 'Human'

    if text.count('-') >= 2 or sum(1 for w in [''.join(l for l in w if l.isalpha()) for w in text.split()] if len(w) >= 7) >= 3 or sum(1 for w in text.split() if w.startswith('(') and w.endswith(')') and len(w) > 2) >= 2:
        detected = 'AI'

    return detected

print(detect_ai("The hypersonic brown enormous fox - jumpingly (over) the lazy dog."))
