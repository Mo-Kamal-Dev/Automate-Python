from pdf2docx import Converter
import os

def pdf_to_docx(pdf_path, docx_path=None):
    """
    Convert one PDF File to Docx
    """
    if not os.path.isfile(pdf_path):
        print(f"File not found:{pdf_path}")
        return False
    
    if docx_path is None:
        docx_path = os.path.splitext(pdf_path)[0] + '.docx'

    print(f"Converting:{os.path.basename(pdf_path)}")
    print(f" Output: {os.path.basename(docx_path)}")

    try:
        cv= Converter(pdf_path)
        cv.convert(docx_path, start = 0, end = None)
        cv.close()
        print("Conversion successful ")
        return True
    except Exception as e:
        print(f"Conversion Failed:{e}")
        return False
    
def convert_folder(folder_path):
    """Convert All .pdf files in a folder to .docx"""
    if not os.path.isdir(folder_path):
        print(f"Folder not found:{folder_path}")
        return
    
    print(f"\nScanning folder:{folder_path}\n")

    count = 0
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(".pdf"):
            pdf_full = os.path.join(folder_path, filename)
            success = pdf_to_docx(pdf_full)
            if success:
                count += 1
    print(f"\nFinished. Converted{count}PDF File(s) to DOCX. ")

if __name__ == "__main__":
    folder = r"C:\Users\Mohamed\Desktop\Automate-Python\PDFs"
    convert_folder(folder)

    input("\nPress Enter to Close... ")