from src.utils.pdfl import PDFLoader
from src.llm.nano import NanoLLM
from src.moderation.moderation import ModerationModule
from src.utils.retry import with_retry

def pipeline(pdf_path:str):
    loader = PDFLoader()
    moderator = ModerationModule()
    llm = NanoLLM()
    text = with_retry(lambda:loader.load(pdf_path))
    mod_result = moderator.check(text)
    if not mod_result["allowed"]:
        return {"allowed": False, "reason": mod_result["reason"]}
    response = with_retry(lambda:llm.generate(text))
    return {"allowed":True,"result": response}
if __name__ == "__main__":
    result = pipeline("task1_data.pdf")
    print(result)