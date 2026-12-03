from collections import deque


class Node:
    def __init__(self):
        self.children = {}
        self.fail = None
        self.output = []


class AhoCorasick:

    def __init__(self, patterns):
        self.root = Node()
        self.build_trie(patterns)
        self.build_failure_links()

    def build_trie(self, patterns):
        for pattern in patterns:
            node = self.root

            for char in pattern:
                if char not in node.children:
                    node.children[char] = Node()

                node = node.children[char]

            node.output.append(pattern)

    def build_failure_links(self):
        queue = deque()

        self.root.fail = self.root

        for child in self.root.children.values():
            child.fail = self.root
            queue.append(child)

        while queue:
            current = queue.popleft()

            for char, child in current.children.items():
                failure = current.fail

                while failure != self.root and char not in failure.children:
                    failure = failure.fail

                if char in failure.children:
                    child.fail = failure.children[char]
                else:
                    child.fail = self.root

                child.output.extend(child.fail.output)
                queue.append(child)

    def search(self, text):
        node = self.root
        results = []

        for i, char in enumerate(text):

            while node != self.root and char not in node.children:
                node = node.fail

            if char in node.children:
                node = node.children[char]

            for pattern in node.output:
                start = i - len(pattern) + 1
                results.append((pattern, start))

        return results


