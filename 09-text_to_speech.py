import pyttsx3
import os
from docx import Document
from PyPDF2 import PdfReader


def read_any_file(file_path):

    if not os.path.exists(file_path):
        print(f"File not Found: {file_path}")
        return
    
    engine = pyttsx3.init()
    text = ""

    ext = file_path.lower()

    try:
        if ext.endswith(".txt"):
            with open(file_path,"r", encoding="utf-8") as f:
                text = f.read()
        
        elif ext.endswith(".docx"):
            doc = Document(file_path)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        
        elif ext.endswith(".pdf"):
            reader = PdfReader(file_path)
            text = "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
        
        else:
            print("Unsupported file type! Only .txt, .docx and Pdf are supported.")
            return
        
        if text.strip():
            print(f"Reading: {os.path.basename(file_path)} ...")
            engine.say(text)
            engine.runAndWait()
            print("Finished reading!")
        else:
            print("No text found in the file.")

    except Exception as e :
        print(f"Error reading file:{e}")

if __name__ == "__main__":
    # file_to_read = r"C:\Users\Mohamed\Documents\Table of Contents.pdf"
    file_to_read = r"C:\Users\Mohamed\Documents\Manual Example.docx"

    read_any_file(file_to_read)
