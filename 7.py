text = """
    Python is a powerful programming language. 

    It is used in data science, web development, automation, and many other fields!

    PYTHON is easy to learn, yet very versatile.
"""

t = text.strip().lower().replace("!", ".")
sentences = [s.strip() for s in t.split(".") if s.strip()]
print(sentences)

first = sentences[0].split()
print(first)
print(first.count("python"))
print(sentences[0].startswith("python"))
print(sentences[0].endswith("language"))

print(len(t))
print(t.count("a"))
print(t.find("data"))

words = t.replace(".", "").split()
print("-".join(words))

freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1
print(freq)

def clean_text(text):
    text = text.lower()
    result = "".join(ch if ch.isalpha() or ch.isspace() else " " for ch in text)
    return " ".join(result.split())

print(clean_text(text))