import os
from unstructured.partition.pdf import partition_pdf
from unstructured.documents.elements import Table, Image, NarrativeText, Title, Text

class LayoutEngine:
    def __init__(self, pdf_path, output_image_dir="data/extracted_images"):
        self.pdf_path = pdf_path
        self.output_image_dir = output_image_dir
        os.makedirs(self.output_image_dir, exist_ok=True)

    def extract_elements(self):
        """
        Uses 'unstructured' with Tesseract + Poppler to detect layout.
        Yields elements in the exact order they appear visually.
        """
        print(f"   🔍 Analyzing Layout (High-Res Mode): {os.path.basename(self.pdf_path)} ...")
        
        # 1. THE HEAVY LIFTING (Computer Vision)
        # strategy="hi_res" forces the use of Tesseract and Poppler
        elements = partition_pdf(
            filename=self.pdf_path,
            strategy="hi_res",                   
            extract_images_in_pdf=True,          
            infer_table_structure=True,          
            image_output_dir_path=self.output_image_dir
        )

        # 2. ITERATE AND NORMALIZE
        for el in elements:
            # --- CASE 1: IMAGES ---
            if isinstance(el, Image):
                yield {
                    "type": "image",
                    "path": el.metadata.image_path,
                    "page_number": el.metadata.page_number
                }

            # --- CASE 2: TABLES ---
            elif isinstance(el, Table):
                yield {
                    "type": "table",
                    "html": el.metadata.text_as_html,
                    "text": el.text,
                    "page_number": el.metadata.page_number
                }

            # --- CASE 3: TEXT ---
            elif isinstance(el, (NarrativeText, Title, Text)):
                # Skip tiny noise artifacts (less than 5 chars)
                if len(str(el.text)) > 5: 
                    yield {
                        "type": "text",
                        "content": el.text,
                        "page_number": el.metadata.page_number
                    }

    def close(self):
        pass