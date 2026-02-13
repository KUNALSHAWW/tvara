import PyPDF2 ##
class PDFLoader:
    def load(self,path:str)->str:
        with open(path,'rb') as f:
            reader = PyPDF2.PdfReader(f)
            text = ""
            for page in reader.pages:
                text+= page.extract_text() or ""
        return text