'''
Author: Tamil Mughilan E
Reg no: 3122225002145
ITA
CAT ASSIGNMENT 1
'''
from collections import Counter
import heapq

# Step 1: extract text 
#Page 145
text = """
Well, I can’t show it you, myself,” the Mock Turtle said : “I’m too stiff. And the Gryphon never learnt it.
“Hadn’t time,” said the Gryphon : “I went to the Classical master, though. He was an old crab, he was.”
“I never went to him,” the Mock Turtle said with a sigh : “he taught Laughing and Grief, they used to say.”
“So he did, so he did,” said the Gryphon, sighing in his turn, and both creatures hid their faces in their paws.
“And how many hours a day did you do lessons?” said Alice, in a hurry to change the subject.
“Ten hours the first day,” said the Mock Turtle : “nine the next, and so on.”
“What a curious plan!” exclaimed Alice.
“That’s the reason they’re called lessons,” the Gryphon remarked : “because they lessen from day to day.”
This was quite a new idea to Alice, and she
"""

# Step 2: Filter only lowercase letters, uppercase letters, and spaces
processedText = ''.join(c for c in text if c.isalpha() or c == ' ')


frequencies = Counter(processedText)

# Step 3: Implement Huffman Coding
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
    
    
    def __lt__(self, other):
        return self.freq < other.freq


def buildHuffmanTree(frequencies):
    heap = [Node(char, freq) for char, freq in frequencies.items()]
    heapq.heapify(heap)
    
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)
    
    return heap[0]


def generate_code(node, prefix="", huffman_codes={}):
    if node is None:
        return
    
    if node.char is not None:
        huffman_codes[node.char] = prefix
    
    generate_code(node.left, prefix + "0", huffman_codes)
    generate_code(node.right, prefix + "1", huffman_codes)
    
    return huffman_codes


huffman_tree = buildHuffmanTree(frequencies)
huffman_codes = generate_code(huffman_tree)


print("Huffman Codes for each character:")
for char, code in huffman_codes.items():
    print(f"'{char}': {code}")


print("\nCharacter Frequencies and Huffman Codes:")
for char, freq in frequencies.items():
    print(f"Character: '{char}', Frequency: {freq}, Huffman Code: {huffman_codes[char]}")
