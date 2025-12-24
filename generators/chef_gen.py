
def text_to_chef(text):
    title = "Hello Mikey World Souffle."
    ingredients = []
    
    # We need unique ingredients for each character to be safe, or just reuse them?
    # Chef allows reusing ingredients if we define them.
    # But usually "Put X into mixing bowl" consumes it? No, it just puts it.
    # "Liquefy contents of the mixing bowl" turns them into liquid (characters).
    # "Pou contents..." outputs them.
    # The Ascii values need to be the initial values of ingredients.
    # BUT, Dry ingredients = values. Liquid = characters.
    # Standard Hello World Chef uses variables like 72 g Haricot beans.
    
    ascii_vals = [ord(c) for c in text]
    
    # We need to list ingredients first.
    # Let's use generic names: Ingredient1, Ingredient2...
    # Or better, "101 g Eggs".
    lines = [title, "", "Ingredients."]
    
    # To make it valid Chef, we need unique names if we want to reference them?
    # Actually, we can just push values.
    # But wait, to output a string, we usually put the ASCII values into the baking dishes.
    # "The baking dishes" are stacks.
    # "Serves 1."
    
    # A simple Chef generator:
    # 1. Define ingredients with values corresponding to unique ASCII chars needed?
    # No, we can just define one ingredient per character in the string to be simple.
    # "72 g Red Salmon"
    # "101 g White Sugar"
    # ...
    # Naming is the hard part.
    # Let's just use "Item A", "Item B"...
    
    import string
    
    for i, val in enumerate(ascii_vals):
        # Ingredient names must be capitalized.
        name = f"Item {i}" 
        # Actually spaces in names are allowed.
        # "72 g H" -> Ingredient "H"
        # Let's just use "Ingredient X"
        lines.append(f"{val} g Ingredient {i}")
        
    lines.append("")
    lines.append("Method.")
    
    # Put them in reverse order?
    # "Liquefy contents of the mixing bowl." -> Turns ingredients into liquid.
    # "Pour contents of the mixing bowl into the baking dish." -> Appends to baking dish.
    # Then "Serves 1" prints the baking dishes?
    
    # Default Chef output:
    # "Serves 1" prints the contents of the *first* baking dish.
    # We need to put items into the mixing bowl in the correct order?
    # Wait, "Liquefy" interprets values as characters.
    # "Pour" moves them to baking dish.
    # To print "H"(72) then "e"(101)...
    # If we put 72 then 101, the bowl has [72, 101].
    # Liquefy -> still [72, 101] but flagged as liquid/char.
    # Pour -> dish has [72, 101].
    # Serves 1 -> prints dish 1? Yes.
    
    for i in range(len(ascii_vals)):
        lines.append(f"Put Ingredient {i} into the mixing bowl.")
        
    lines.append("Liquefy contents of the mixing bowl.")
    lines.append("Pour contents of the mixing bowl into the baking dish.")
    lines.append("")
    lines.append("Serves 1.")
    
    return "\n".join(lines)

print(text_to_chef("Hello Mikey World!"))
