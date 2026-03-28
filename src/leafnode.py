from htmlnode import HTMLNode

class LeafNode(HTMLNode):
    def __init__(self, tag: str, value: str, props: dict = None):
        super().__init__(None if not tag else tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError("All leaf node must have value")
        
        if not self.tag:
            return self.value
        
        if self.tag == "img":
            return f"<{self.tag}{self.props_to_html()} />"
        
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
    
    def __repr__(self):
        return f"LeafNode(Tag: {self.tag}, Value: {self.value}, Props: {self.props})"
    