class ModerationModule:
    BLOCKED_WORDS=["hack","illegal","bomb","kill"]
    def check(self,text:str):
        lower_text = text.lower()
        for word in self.BLOCKED_WORDS:
            if word in lower_text:
                return {
                    "allowed": False,
                    "reason":f"Contains prohibited content:'{word}'"
                }
            return {"allowed": True}