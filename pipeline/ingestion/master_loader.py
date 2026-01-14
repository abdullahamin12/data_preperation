import os
from pipeline.ingestion.layout_engine import LayoutEngine
from pipeline.ingestion.image_processor import ImageProcessor
from pipeline.ingestion.table_processor import TableProcessor

class MasterLoader:
    def __init__(self):
        # Initialize the processors (The "Eyes" and the "Data Analyst")
        self.img_proc = ImageProcessor()
        self.tbl_proc = TableProcessor()

    def ingest_file(self, pdf_path):
        """
        Reads a PDF and converts it into a rich text stream with 
        embedded image descriptions and table summaries.
        """
        if not os.path.exists(pdf_path):
            return f"[ERROR] File not found: {pdf_path}"

        print(f"🚀 STARTING INGESTION: {pdf_path}")
        
        # Start the Layout Engine (Uses Tesseract + Unstructured)
        layout = LayoutEngine(pdf_path)
        full_document_text = ""
        
        # Iterate through elements in the exact order they appear on the page
        for element in layout.extract_elements():
            
            # --- 1. HANDLE IMAGES ---
            if element["type"] == "image":
                # Send the image file to LLaVA on the GPU
                description = self.img_proc.process(element["path"])
                full_document_text += description

            # --- 2. HANDLE TABLES ---
            elif element["type"] == "table":
                # Send the table data to Llama-3 on the GPU
                # We try to use the HTML structure first, then fallback to text
                table_content = element.get("html") or element.get("text")
                summary = self.tbl_proc.process(table_content)
                full_document_text += summary

            # --- 3. HANDLE TEXT ---
            elif element["type"] == "text":
                # Just add the text to our stream
                full_document_text += element["content"] + "\n\n"

        print("✅ INGESTION COMPLETE.")
        return full_document_text