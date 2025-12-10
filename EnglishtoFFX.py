import tkinter as tk
from tkinter import ttk, messagebox

class TextCodeConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Custom Hex Text Encoder")
        self.root.geometry("700x600")
        
        # Define the magnitude of styling (Padding/Fonts)
        self.pad_x = 10
        self.pad_y = 10
        self.btn_pad = 5
        
        # 1. THE DATA MAPPING
        # Parsing the raw data provided into a dictionary
        # We need Reverse mapping: Character -> Hex Code
        self.char_map = {
            '0': '30', '1': '31', '2': '32', '3': '33', '4': '34', '5': '35', '6': '36', '7': '37', '8': '38', '9': '39',
            ' ': '3A', '!': '3B', '"': '3C', '#': '3D', '$': '3E', '%': '3F', '&': '40', "'": '41', '(': '42', ')': '43',
            '*': '44', '+': '45', ',': '46', '-': '47', '.': '48', '/': '49', ':': '4A', ';': '4B', '<': '4C', '=': '4D',
            '>': '4E', '?': '4F', '@': '00', # @ not in list, handling gracefully if needed
            'A': '50', 'B': '51', 'C': '52', 'D': '53', 'E': '54', 'F': '55', 'G': '56', 'H': '57', 'I': '58', 'J': '59',
            'K': '5A', 'L': '5B', 'M': '5C', 'N': '5D', 'O': '5E', 'P': '5F', 'Q': '60', 'R': '61', 'S': '62', 'T': '63',
            'U': '64', 'V': '65', 'W': '66', 'X': '67', 'Y': '68', 'Z': '69',
            '[': '6A', '\\': '6B', ']': '6C', '^': '6D', '_': '6E', '‘': '6F',
            'a': '70', 'b': '71', 'c': '72', 'd': '73', 'e': '74', 'f': '75', 'g': '76', 'h': '77', 'i': '78', 'j': '79',
            'k': '7A', 'l': '7B', 'm': '7C', 'n': '7D', 'o': '7E', 'p': '7F', 'q': '80', 'r': '81', 's': '82', 't': '83',
            'u': '84', 'v': '85', 'w': '86', 'x': '87', 'y': '88', 'z': '89',
            '{': '8A', '|': '8B', '}': '8C', '~': '8D', '·': '8E', '【': '8F', '】': '90',
            '♪': '91', '♥': '92', 'Œ': '93', '“': '94', '”': '95', '—': '96', 'œ': '97', '¡': '98',
            '↑': '99', '↓': '9A', '←': '9B', '→': '9C', '¨': '9D', '«': '9E', '°': '9F', 
            '»': 'A1', '¿': 'A2',
            'À': 'A3', 'Á': 'A4', 'Â': 'A5', 'Ä': 'A6', 'Ç': 'A7', 'È': 'A8', 'É': 'A9', 'Ê': 'AA', 'Ë': 'AB',
            'Ì': 'AC', 'Í': 'AD', 'Î': 'AE', 'Ï': 'AF', 'Ñ': 'B0', 'Ò': 'B1', 'Ó': 'B2', 'Ô': 'B3', 'Ö': 'B4',
            'Ù': 'B5', 'Ú': 'B6', 'Û': 'B7', 'Ü': 'B8', 'ß': 'B9',
            'à': 'BA', 'á': 'BB', 'â': 'BC', 'ä': 'BD', 'ç': 'BE', 'è': 'BF', 'é': 'C0', 'ê': 'C1', 'ë': 'C2',
            'ì': 'C3', 'í': 'C4', 'î': 'C5', 'ï': 'C6', 'ñ': 'C7', 'ò': 'C8', 'ó': 'C9', 'ô': 'CA', 'ö': 'CB',
            'ù': 'CC', 'ú': 'CD', 'û': 'CE', 'ü': 'CF',
            'ƒ': 'D1', '„': 'D2', '…': 'D3', '’': 'D5', '™': 'D9', '›': 'DB', '§': 'DC', '©': 'DD', 'ᵃ': 'DE',
            '®': 'DF', '±': 'E0', '²': 'E1', '³': 'E2', '¼': 'E3', '½': 'E4', '¾': 'E5', '×': 'E6', '÷': 'E7',
            '‹': 'E8', '⋯': 'E9', 'ă': 'EB', '★': 'EC', '☆': 'ED', '■': 'EE', '∞': 'EF', '□': 'F0', '℠': 'F1'
        }
        
        # 2. SETUP UI
        self.setup_ui()

    def setup_ui(self):
        # --- Input Section ---
        input_frame = ttk.LabelFrame(self.root, text="Type Text Here", padding=self.pad_x)
        input_frame.pack(fill="both", expand=True, padx=self.pad_x, pady=self.pad_y)

        self.input_text = tk.Text(input_frame, height=8, font=("Consolas", 12))
        self.input_text.pack(fill="both", expand=True)
        # Bind key release to update code in real-time
        self.input_text.bind("<KeyRelease>", self.convert_text_to_code)

        # --- Special Buttons Section ---
        # Feature: Buttons for characters that are hard to type
        btn_frame = ttk.LabelFrame(self.root, text="Special Characters (Click to Insert)", padding=self.pad_x)
        btn_frame.pack(fill="x", padx=self.pad_x, pady=5)

        special_chars = ['★', '♥', '♪', '∞', '™', '©', '®', '↑', '↓', '←', '→']
        
        # Grid layout for buttons
        for i, char in enumerate(special_chars):
            b = ttk.Button(btn_frame, text=char, width=5, command=lambda c=char: self.insert_char(c))
            b.grid(row=0, column=i, padx=2, pady=2)

        # --- Output Section ---
        output_frame = ttk.LabelFrame(self.root, text="Generated Code", padding=self.pad_x)
        output_frame.pack(fill="both", expand=True, padx=self.pad_x, pady=self.pad_y)

        self.output_text = tk.Text(output_frame, height=8, state="disabled", font=("Consolas", 12), bg="#f0f0f0")
        self.output_text.pack(fill="both", expand=True)

        # --- Control Buttons ---
        ctrl_frame = ttk.Frame(self.root)
        ctrl_frame.pack(fill="x", padx=self.pad_x, pady=self.pad_y)

        ttk.Button(ctrl_frame, text="Clear All", command=self.clear_all).pack(side="left", padx=5)
        ttk.Button(ctrl_frame, text="Copy Code to Clipboard", command=self.copy_to_clipboard).pack(side="right", padx=5)

    def convert_text_to_code(self, event=None):
        """Converts the typed text into the hex codes defined in char_map."""
        content = self.input_text.get("1.0", "end-1c")
        code_output = []
        
        for char in content:
            # Handle standard newlines
            if char == '\n':
                code_output.append('\n')
                continue
                
            # Get code from map, or use [?] if character is unknown
            code = self.char_map.get(char)
            
            if code:
                code_output.append(code)
            else:
                # Fallback for characters not in the list
                code_output.append(f"[?{char}?]")

        # Join with spaces for readability
        final_string = " ".join(code_output)
        
        # Clean up the output so newlines don't look like "30 31 \n 32" but actually break the line
        final_string = final_string.replace(" \n ", "\n").replace("\n ", "\n").replace(" \n", "\n")

        # Update Display
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", final_string)
        self.output_text.config(state="disabled")

    def insert_char(self, char):
        """Inserts a special character at the cursor position and triggers update."""
        self.input_text.insert("insert", char)
        self.convert_text_to_code()

    def clear_all(self):
        """Clears both boxes."""
        self.input_text.delete("1.0", "end")
        self.convert_text_to_code()

    def copy_to_clipboard(self):
        """Copies the result to clipboard."""
        code = self.output_text.get("1.0", "end-1c")
        self.root.clipboard_clear()
        self.root.clipboard_append(code)
        messagebox.showinfo("Success", "Code copied to clipboard!")

if __name__ == "__main__":
    root = tk.Tk()
    # Optional styling for a cleaner look
    style = ttk.Style()
    style.theme_use('clam')
    
    app = TextCodeConverter(root)
    root.mainloop()
