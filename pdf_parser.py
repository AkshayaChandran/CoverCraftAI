import PyPDF2
from io import BytesIO

def extract_text_from_pdf(uploaded_file):
    """
    Extract text from uploaded PDF file
    """
    try:
        # Create a PDF reader object
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        
        # Extract text from each page
        text = ""
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text += page.extract_text()
        
        return text
    
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"

if __name__ == "__main__":
    print("PDF Parser module is ready!")