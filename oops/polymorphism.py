class Document:
    def export(self):
        print("Exporting generic document...")

class Report(Document):
    def export(self):
        print("Exporting report as PDF.")

class Invoice(Document):
    def export(self):
        print("Exporting invoice as Excel.")

def export_document(doc: Document):
    doc.export()

export_document(Report())
export_document(Invoice())
