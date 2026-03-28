from htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list["HTMLNode"], props: dict = None):
        super().__init__(tag, children=children, props=props)

    def to_html(self):
        if not self.tag:
            raise ValueError("Tag cannot be empty.")
        if not self.children:
            raise ValueError("Children cannot be empty.")
        
        result = f"<{self.tag}{self.props_to_html()}>"
        for child in self.children:
            result += child.to_html()
        result += f"</{self.tag}>"
        return result
    
    def __repr__(self):
        return f"ParentNode(Tag: {self.tag}, Children: {self.children}, Props: {self.props})"
    