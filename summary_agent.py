import os
import logging
from openai import OpenAI
from dotenv import load_dotenv
from utils import file_handler

load_dotenv()
logging.basicConfig(level=logging.ERROR)

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
client = OpenAI(api_key=OPENAI_API_KEY)

output_format = {}
model_selected = "gpt-4o-mini"

def generate_summary(filepath):
    input_text = file_handler.extract_pdf_text(filepath)
    #input_text = file_handler.load_json(filepath) 
    system_prompt = f"""
    Summarize the following:
    {input_text}
    """
    
    try:
        response = client.responses.create(
            model=model_selected,
            instructions=system_prompt,
            input=[
                {
                    "role": "user",
                    "content": [
                        {
                            "text": input_text,
                            "type": "input_text",
                        }
                    ],
                }
            ],
            text=output_format,
            temperature=1,
            max_output_tokens=2048,
            top_p=1,
            store=False,
        )
        file_handler.save_to_file(response.id, model_selected, system_prompt, response.output_text)
        return response.output_text
    except Exception as e:
        logging.error(e)
        return f"An unexpected error occurred: {e}"