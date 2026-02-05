import datetime
import json
import PyPDF2

def load_json(file_path):
    with open(file_path, "r") as f:
        return json.load(f)

def save_to_file(responce_id, language_model, system_prompt, results):
    filename = datetime.datetime.now()
    filename = filename.strftime("%Y%m%d%H%M%S%f")
    file_contents = f"""
Response Id: {responce_id}
Language Model: {language_model}
System Prompt: {system_prompt}
Results: {results}
"""
    file = open("./" + filename + '.txt', 'w')
    file.write(file_contents)
    file.close()

def extract_pdf_text(filepath):
    """Extract text from PDF file"""
    try:
        with open(filepath, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            
            for page in pdf_reader.pages:
                text += page.extract_text()
            
            return text
            
    except Exception as e:
        return f"Error processing PDF: {str(e)}"

def save_pdf_summary(filepath, summary, language_model="default"):
    """Save PDF summary with metadata"""
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S%f")
    filename = f"summary_{timestamp}.txt"
    
    file_contents = f"""
PDF File: {filepath}
Language Model: {language_model}
Summary Generated: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Results: {summary}
"""
    
    with open(f"./downloaded_papers/{filename}", 'w') as file:
        file.write(file_contents)
    
    return filename