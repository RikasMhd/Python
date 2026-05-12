import re
"""
text="Contect me at 123-456-789"
digits=re.findall(r"\d+", text)
print(digits)

updated_text=re.sub(r"\d","X", text)
print(updated_text)
"""

def clean_text(text):
    #Remove Punctuation
    text=re.sub(r"[^\w\s]","",text)
    #Remove Extra Spaces
    text=" ".join(text.split())
    #Convert into Lower
    return text.lower()

input_text="    Hello ,World!!!! Welcome to Python Programming"
cleaned_text=clean_text(input_text)
print("Cleanned Text :",cleaned_text)