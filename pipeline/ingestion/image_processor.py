from pipeline import models
import os

class ImageProcessor:
    def process(self, image_path):
        """
        Sends image to LLaVA (on GPU) and returns a text description.
        """
        if not os.path.exists(image_path):
            return "[ERROR: Image file not found]"

        print(f"   👀 LLaVA Viewing: {os.path.basename(image_path)}...")
        
        try:
            # 1. Send to GPU
            description = models.describe_image(image_path)
            
            # 2. Format the output
            formatted_output = f"\n\n[VISUAL CONTEXT]\n{description}\n[END VISUAL CONTEXT]\n\n"
            return formatted_output

        except Exception as e:
            print(f"   ❌ LLaVA Error: {e}")
            return f"[ERROR Processing Image: {e}]"