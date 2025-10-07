Morse Code Translator (Python + Tkinter)

This project is a Morse Code Translator built with Python and Tkinter.
It allows you to encode normal text into Morse code and decode Morse code back into text using a simple graphical user interface.

I.Technologies Used
Python 3.x
Tkinter – for the graphical user interface (window, buttons, text boxes)

II. Requirements
Python 3.x installed
Tkinter (usually included with Python by default)

III. How the Program Works
1. Dictionaries:
morse_text → maps Morse code to letters and numbers.
text_morse → inverse mapping (letters/numbers to Morse).
2.Encoding:
Converts user input text (A–Z, 0–9, basic symbols) into Morse code.
Unknown characters are marked with [ERROR].
3.Decoding:
Splits Morse input by spaces (" ") for letters and by slashes ("/") for words.
Translates each symbol into text.
Unknown sequences are marked with [ERROR].
4.Graphical Interface (Tkinter):
Input box for text or Morse code.
5.Two buttons:
Encode (Text → Morse)
Decode (Morse → Text)
Output box that displays the result.
Custom colors for better readability (blue labels, green/red buttons, dark output box).
