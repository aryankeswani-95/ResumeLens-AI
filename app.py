from modules.pdf_parser import extract_text_from_pdf

extracted_text = extract_text_from_pdf("sample_resume.pdf")
print(repr(extracted_text))