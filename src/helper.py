import os
from pathlib import Path
from typing import BinaryIO, Union

import pymupdf
from dotenv import load_dotenv
import openai
load_dotenv()

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

PdfSource = Union[str, Path, bytes, BinaryIO]

def extract_text_from_pdf(uploaded_file: PdfSource) -> str:
    try:
        if isinstance(uploaded_file, (str, Path)):
            doc = pymupdf.open(uploaded_file)
        else:
            pdf_bytes = uploaded_file if isinstance(uploaded_file, bytes) else uploaded_file.read()
            doc = pymupdf.open(stream=pdf_bytes, filetype="pdf")

        with doc:
            text = ""
            for page in doc:
                text += str(page.get_text("text"))
            return text
    except FileNotFoundError:
        raise FileNotFoundError(f"PDF not found: {uploaded_file}")
    except Exception as e:
        raise ValueError(f"Could not extract text from PDF: {e}") from e

def ask_openai(prompt: str, max_tokens = 500) -> str:
    response = client.chat.completions.create(
        model= "gpt-4o",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.5,
        max_tokens=max_tokens
    )

    content = response.choices[0].message.content
    if not content:
        raise ValueError("OpenAI returned an empty response")
    return content

