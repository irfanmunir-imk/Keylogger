from collections import Counter

with open("keylog.txt") as f:
    lines = f.readlines()

keys = [l.split("KEY: '")[1][0] for l in lines if "KEY:" in l]
specials = [l.split("SPECIAL: ")[1].strip() for l in lines if "SPECIAL:" in l]

print(f"Total keystrokes: {len(lines)}")
print(f"Regular keys: {len(keys)}")
print(f"Special keys: {len(specials)}")
print(f"\nMost used keys: {Counter(keys).most_common(5)}")
print(f"Special key counts: {Counter(specials).most_common()}")