print("1. Python is starting...")
import os
import sys

# Flush output immediately so you see it instantly
sys.stdout.reconfigure(line_buffering=True)

print("2. Importing standard libraries... Done.")

print("3. Importing 'master_loader' (This might take a moment)...")
try:
    from pipeline.ingestion.master_loader import MasterLoader
    print("   ✅ 'master_loader' imported successfully.")
except Exception as e:
    print(f"   ❌ CRITICAL ERROR importing master_loader: {e}")
    sys.exit(1)

def run_test():
    print("\n4. STARTING FUNCTION: run_test()")
    
    # Check PDF Folder
    pdf_folder = "data/input_pdfs"
    print(f"5. Checking folder: {pdf_folder}...")
    
    if not os.path.exists(pdf_folder):
        print(f"   ❌ Folder not found. Creating {pdf_folder}...")
        os.makedirs(pdf_folder)
        print("   👉 Please put a PDF file in there and run again.")
        return

    files = [f for f in os.listdir(pdf_folder) if f.lower().endswith('.pdf')]
    if not files:
        print(f"   ❌ No PDFs found in {pdf_folder}.")
        print("   👉 Please paste a PDF file inside 'data/input_pdfs/'")
        return
    
    pdf_path = os.path.join(pdf_folder, files[0])
    print(f"6. Found PDF: {files[0]}")

    # Initialize
    print("7. Initializing MasterLoader class...")
    loader = MasterLoader()
    
    # Run
    print("8. Calling 'ingest_file' (Sending to Tesseract & GPU)...")
    print("   ⏳ PLEASE WAIT: This can take 10-20 seconds per page...")
    
    result = loader.ingest_file(pdf_path)
    
    print("\n9. RESULT RECEIVED!")
    print("="*30)
    print(result[:500])
    print("="*30)

if __name__ == "__main__":
    # This is the line that actually makes the script run
    run_test()