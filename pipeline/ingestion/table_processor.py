from pipeline import models
from langchain_core.prompts import ChatPromptTemplate

class TableProcessor:
    def __init__(self):
        self.llm = models.get_main_llm()
        
        self.prompt = ChatPromptTemplate.from_template(
            """
            You are an expert technical analyst. 
            Summarize this table. Extract key values and relationships.
            
            RAW TABLE DATA:
            {table_data}
            
            SUMMARY:
            """
        )

    def process(self, table_content):
        """
        Sends table data to Llama-3 (on GPU) and returns a summary.
        """
        print("   📊 Llama-3 Analyzing Table...")
        
        try:
            chain = self.prompt | self.llm
            response = chain.invoke({"table_data": table_content})
            summary = response.content if hasattr(response, 'content') else str(response)
            
            formatted_output = f"\n\n[TABLE DATA]\n{table_content}\n[TABLE ANALYSIS]\n{summary}\n[END TABLE]\n\n"
            return formatted_output

        except Exception as e:
            print(f"   ❌ Table Error: {e}")
            return f"[ERROR Processing Table: {e}]"