import fitz
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class PDFLoader:

    def __init__(self, data_folder=None):
        if data_folder is None:
            self.data_folder = BASE_DIR / "data"
        else:
            self.data_folder = Path(data_folder)

    def load_documents(self):

        documents = []

        pdf_files = self.data_folder.rglob("*.pdf")

        for pdf in pdf_files:

            print(f"Loading: {pdf.name}")

            try:

                document = fitz.open(pdf)

                text = ""

                for page in document:
                    text += page.get_text()

                document.close()

                documents.append({
                    "source": str(pdf),
                    "text": text
                })

            except Exception as e:
                print(f"Error reading {pdf.name}")
                print(e)

        return documents