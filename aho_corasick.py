from collections import deque  # Used to create a queue for BFS


# Represents one node in the Trie
class Node:
    def __init__(self):
        self.children = {}  # Stores child nodes
        self.fail = None    # Stores the failure link
        self.output = []    # Stores patterns ending at this node


# Implements the Aho-Corasick algorithm
class AhoCorasick:

    def __init__(self, patterns):
        self.root = Node()  # Creates the root node
        self.build_trie(patterns)  # Builds the Trie
        self.build_failure_links()  # Creates failure links

    # Builds the Trie using the given patterns
    def build_trie(self, patterns):
        for pattern in patterns:
            node = self.root  # Start from the root

            for char in pattern:
                if char not in node.children:
                    node.children[char] = Node()  # Create a new node

                node = node.children[char]  # Move to the next node

            node.output.append(pattern)  # Store the completed pattern

    # Builds failure links using BFS
    def build_failure_links(self):
        queue = deque()  # Create an empty queue

        self.root.fail = self.root  # Root points to itself

        # Set failure links for root's children
        for child in self.root.children.values():
            child.fail = self.root
            queue.append(child)

        # Process nodes level by level
        while queue:
            current = queue.popleft()

            for char, child in current.children.items():
                failure = current.fail

                # Follow failure links until a valid transition is found
                while failure != self.root and char not in failure.children:
                    failure = failure.fail

                if char in failure.children:
                    child.fail = failure.children[char]
                else:
                    child.fail = self.root

                # Copy patterns from the failure node
                child.output.extend(child.fail.output)

                queue.append(child)  # Add child to the queue

    # Searches for all patterns in the given text
    def search(self, text):
        node = self.root  # Start searching from the root
        results = []  # Stores all matches

        # Read the text character by character
        for i, char in enumerate(text):

            # Follow failure links if no transition exists
            while node != self.root and char not in node.children:
                node = node.fail

            # Move to the next node if possible
            if char in node.children:
                node = node.children[char]

            # Check for matched patterns
            for pattern in node.output:
                start = i - len(pattern) + 1  # Calculate starting position
                results.append((pattern, start))

        return results  # Return all matches


