
def text_to_brainfuck(text):
    result = ""
    for char in text:
        result += "+" * ord(char) + ".>"
    # Optimized version would be better, but this is guaranteed correct logic for "simple" BF interpreters that support large cells, 
    # though standard BF cells are 8 bit. 
    # Let's do a slightly smarter version with a clearing loop to be safe for 8-bit wrap?
    # No, actually, creating a fresh loop for each char is easier for a reliable "Hello" script without a proper optimizer.
    # However, standard BF is 8-bit wrapping usually. 
    # Let's simple write (+) N times. 
    # Better: use a common 'base' to reach nearby chars?
    # For this task, I'll stick to a known generator implementation logic if possible, 
    # but since I cannot import external libs, I'll write a crude one:
    # Set cell 0 to near the target ascii, then adjust.
    # "Hello Mikey World!"
    # Ascii: 72, 101, 108, ..
    # I'll just do the dumb approach: [+] to clear, then +++++... . 
    # This produces large files but they work.
    pass

# Actually, I'll just write the hardcoded BF logic for "Hello Mikey World!" 
# based on a simple delta strategy.
targets = [ord(c) for c in "Hello Mikey World!"]
code = ""
current = 0
for target in targets:
    delta = target - current
    if delta > 0:
        code += "+" * delta
    elif delta < 0:
        code += "-" * (-delta)
    code += "."
    current = target
print(code)
