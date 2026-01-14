# pipeline/config.py

# 1. LOCAL OLLAMA URL
# Since you are on your own PC, this is the standard port.
OLLAMA_BASE_URL = "http://localhost:11434"

# 2. MODEL NAMES
LLM_MODEL_NAME = "llama3:8b-instruct-q5_K_M"       # For text and tables
VISION_MODEL_NAME = "llava"     # For images

# 3. NEO4J DATABASE (We will set this up later)
NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "your_password"