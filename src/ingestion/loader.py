from pathlib import Path


class DocumentLoader:
    def __init__(self, data_dir: str):
        self.data_dir = Path(data_dir)

    def load(self):
        documents = []

        for file in self.data_dir.glob("**/*.txt"):
            text = file.read_text(encoding="utf-8")

            documents.append({
                "text": text,
                "source": str(file)
            })

        return documents