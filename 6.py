scores = {"Alice": 85, "Bob": 90}
scores["Charlie"] = 78
scores["Bob"] = 95
print(scores.get("Bob"))
print(scores.get("Dave", "не найден"))

scores.pop("Alice")
print(scores)
assert "Alice" not in scores
print(len(scores))
print(list(scores.keys()))
print(list(scores.values()))