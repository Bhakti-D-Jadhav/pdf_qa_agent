from pypdf import PdfReader             # Imports PdfReader from the pypdf library.

def load_pdf(path):
    """
    Extract text from PDF file
    """
    reader = PdfReader(path)            # Open the PDF file using PdfReader
    text = ""

    for page in reader.pages:               # Loop through each page in the PDF
        page_text = page.extract_text()     # Extract text from the current page
        if page_text:                       # Add the text only if extraction was successful
            text += page_text               # Append page text and add a newline

    return text                             # Return the complete extracted text