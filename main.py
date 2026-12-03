from aho_corasick import AhoCorasick
if __name__ == "__main__":

    patterns = ["she", "he", "sea", "shell"]
    text = "she sells sea shells"

    matcher = AhoCorasick(patterns)

    results = matcher.search(text)

    print("Text:", text)
    print("\nPatterns:", patterns)
    print("\nMatches found:")

    for pattern, position in results:
        print(f"Pattern '{pattern}' found at position {position}")