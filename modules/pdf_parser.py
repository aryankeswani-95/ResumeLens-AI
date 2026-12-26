import pymupdf


def extract_text_from_pdf(pdf_path):
    try:
        with pymupdf.open(pdf_path) as doc:
            text = ""

            for pdf_pages in range(len(doc)):
                page = doc[pdf_pages]
                text = text + page.get_text()

            return text

    except Exception as e:
        print("PDF extraction failed : ", e)
        return None

