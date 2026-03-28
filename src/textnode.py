from enums.text_type import TextType

class TextNode:
    def __init__(self, content: str, text_type: TextType, url: str = None):
        self.text = content
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        if not isinstance(other, TextNode):
            return False
        return (self.text == other.text 
                and self.text_type == other.text_type 
                and self.url == other.url
        )
    
    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
