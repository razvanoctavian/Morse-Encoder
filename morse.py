#GUI interface
import tkinter as tk

#-------------------------------------------------------------------------------------

#GLOBAL VARIABLES
#Dictionary: key:value pair -> morse:text
morse_text = {
     '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
     '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
     '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
     '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
     '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
     '--..': 'Z',
     '.----': '1', '..---': '2', '...--': '3', '....-': '4', '.....': '5',
     '-....': '6', '--...': '7', '---..': '8', '----.': '9', '-----': '0',
     '--..--': ',', '.-.-.-': '.', '..--..': '?', '-..-.': '/',
     '-....-': '-', '-.--.': '(', '-.--.-': ')'
 }

#Dictionary: key:value pair -> text:morse
text_morse={value:key for key, value in morse_text.items()}
text_morse[" "]="/" #treating individually for space

#-------------------------------------------------------------------------------------

#DECODE
#1)Word
def decode_word(word):
    letters=word.split(" ") #break down the morse word into letters (separated by " ")
    decoded="" #new word in normal letter
    for i in letters:
        decoded+=morse_text.get(i,"[ERROR]") #if not recognized we add [ERROR]
    return decoded

#2)Sentence
def decode_sentence(sentence):
    words=sentence.split(" / ") #break down the morse word into words (separated by " / ")
    decoded="" #the decoded sentence
    for i in words:
        decoded+=decode_word(i)+" "
    return decoded.rstrip() #delete last space from right

#-------------------------------------------------------------------------------------

#ENCODE
def encode(sentence):
    sentence=sentence.upper() #transformation of the sentence in upper letters
    encoded="" #the encoded sentence initially ""
    for i in sentence:
        encoded+=text_morse.get(i, "[ERROR]")+" " #if not recognized we add [ERROR]
    return encoded.rstrip() #delete last space from right

#-------------------------------------------------------------------------------------

#GUI

def gui(): #function for the window pop-up

    #FUNCTIONS

    #encode
    def encode_action():
        #reading the input text from the input box (from line 1, character 0 to the end)
        text=entry_text.get("1.0", tk.END).strip() #remove extra spaces and newline
        #encoding in morse code
        result=encode(text)
        #delete old output
        output.delete("1.0", tk.END)
        #insert the new encoded result into the output box
        output.insert(tk.END, result)
    
    #decode
    def decode_action():
        #reading the morse input from the input box
        morse=entry_text.get("1.0",tk.END).strip()
        #decoding morse code
        result=decode_sentence(morse)
         #delete old output
        output.delete("1.0", tk.END)
        #insert the new encoded result into the output box
        output.insert(tk.END, result)
    
     #INTERFACE
     
    #the main application window
    root=tk.Tk()
    #set the window title 
    root.title("Morse Code Translator")
    #change background color of the window 
    root.configure(bg="lightblue")
    #create label and add it to the window 
    tk.Label(root, text="Enter text or Morse code: ", #text
             bg="lightblue", #background
             fg="darkblue", #text color
             font=("Arial", 12, "bold")).pack() #text font
    #text box for user input
    entry_text = tk.Text(root, height=3, width=50, #dimensions
                         bg="lightgray", #background color
                         fg="black", #text color
                         bd=2, #borders width
                         highlightthickness=2, #border thickness
                         highlightbackground="grey", #border color when not focused
                         highlightcolor="blue") #border color when focused 
    #place the text box in the window
    entry_text.pack()  
    #button for encoding text to morse (linked to encode_action())
    tk.Button(root, 
              text="Encode (Text → Morse)", #text
              command=encode_action, 
              bg="green", #background color
              fg="white", #text color
              activebackground="darkgreen", #background when pressed
              activeforeground="yellow").pack(pady=5)  #text color when pressed
    #button for decoding linked to decode_action()
    tk.Button(root, 
              text="Decode (Morse → Text)", #text
              command=decode_action,
              bg="red", #background color
              fg="white", #text color
              activebackground="darkred", #background when pressed
              activeforeground="black").pack(pady=5)  #text color when pressed
    #label for result
    tk.Label(root, text="Result:").pack()  
    #box for output
    output = tk.Text(root, height=3, width=50, #dimensions
                     bg="#2F2F2F", #background color
                     fg="white", #text color
                     highlightthickness=2, #border thickness
                     highlightbackground="grey", #border color when not focused
                     highlightcolor="grey") #border color when focused 
    #output in the window
    output.pack()
    #start the main event
    root.mainloop()

#-------------------------------------------------------------------------------------

#MAIN
def main():
    gui()

#-------------------------------------------------------------------------------------

#CALL 
main()