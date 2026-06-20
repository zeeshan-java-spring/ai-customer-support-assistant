
import os

def load_documents(data_folder="data"):

    documents = []

    for filename in os.listdir(data_folder):

        filepath = os.path.join(data_folder, filename)

        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()

        documents.append({
            "source": filename,
            "content": text
        })

    return documents
