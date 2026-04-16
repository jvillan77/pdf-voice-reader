

import pyttsx3
import PyPDF2
import os
from pathlib import Path

# UPDATE THIS PATH TO YOUR HCI FOLDER
folder_path = r"C:\Users\JVILLAN\Desktop\HCI"  # Change this to your actual path

def get_pdf_files(folder_path):
    """Get all PDF files from the folder"""
    pdf_files = list(Path(folder_path).glob("*.pdf"))
    return pdf_files

def display_menu(pdf_files):
    """Show a menu of PDF files to choose from"""
    print("\n" + "="*50)
    print("📚 AVAILABLE PDF FILES")
    print("="*50)
    for i, pdf in enumerate(pdf_files, 1):
        print(f"{i}. {pdf.name}")
    print("0. Exit")
    print("="*50)

def read_pdf_aloud(pdf_path):
    """Extract text from PDF and read it aloud"""
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 0.9)
        
        print(f"\n🔊 Reading: {pdf_path.name}")
        engine.say(f"Now reading {pdf_path.name}")
        engine.runAndWait()
        
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            total_pages = len(reader.pages)
            print(f"📄 Total pages: {total_pages}")
            
            for page_num, page in enumerate(reader.pages, 1):
                text = page.extract_text()
                if text.strip():
                    print(f"Reading page {page_num}/{total_pages}...")
                    engine.say(f"Page {page_num}")
                    engine.runAndWait()
                    engine.say(text)
                    engine.runAndWait()
        
        print("✅ Finished reading!")
        
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    if not os.path.exists(folder_path):
        print(f"❌ Folder not found: {folder_path}")
        print("\n📝 Please update the folder_path variable with:")
        print('   folder_path = r"C:\\Users\\JVILLAN\\Desktop\\HCI"')
        return
    
    pdf_files = get_pdf_files(folder_path)
    
    if not pdf_files:
        print(f"❌ No PDF files found in {folder_path}")
        return
    
    while True:
        display_menu(pdf_files)
        
        try:
            choice = int(input(f"\n👉 Enter your choice (0-{len(pdf_files)}): "))
            
            if choice == 0:
                print("👋 Goodbye!")
                break
            elif 1 <= choice <= len(pdf_files):
                selected_pdf = pdf_files[choice - 1]
                read_pdf_aloud(selected_pdf)
                input("\nPress Enter to continue...")
            else:
                print(f"❌ Invalid choice")
        except ValueError:
            print("❌ Please enter a number")

if __name__ == "__main__":
    main()