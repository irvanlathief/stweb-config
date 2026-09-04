"""
Content Parser
Converts Notion content to various formats
"""

import re
from typing import Dict, List
from html import escape


class ContentParser:
    """
    Parse and transform content between formats
    """
    
    def __init__(self):
        pass
    
    def notion_to_html(self, notion_blocks: List[Dict]) -> str:
        """
        Convert Notion blocks to HTML
        
        Args:
            notion_blocks: List of Notion block objects
            
        Returns:
            HTML string
        """
        html_parts = []
        
        for block in notion_blocks:
            block_type = block.get("type")
            html = self._block_to_html(block, block_type)
            if html:
                html_parts.append(html)
        
        return "\n".join(html_parts)
    
    def _block_to_html(self, block: Dict, block_type: str) -> str:
        """Convert a single Notion block to HTML"""
        
        handlers = {
            "paragraph": self._paragraph_to_html,
            "heading_1": lambda b: self._heading_to_html(b, 1),
            "heading_2": lambda b: self._heading_to_html(b, 2),
            "heading_3": lambda b: self._heading_to_html(b, 3),
            "bulleted_list_item": self._bullet_to_html,
            "numbered_list_item": self._numbered_to_html,
            "quote": self._quote_to_html,
            "code": self._code_to_html,
        }
        
        handler = handlers.get(block_type)
        if handler:
            return handler(block)
        
        return ""
    
    def _paragraph_to_html(self, block: Dict) -> str:
        """Convert paragraph block to HTML"""
        text = self._rich_text_to_html(block.get("paragraph", {}).get("rich_text", []))
        return f"<p>{text}</p>"
    
    def _heading_to_html(self, block: Dict, level: int) -> str:
        """Convert heading block to HTML"""
        text = self._rich_text_to_html(
            block.get(f"heading_{level}", {}).get("rich_text", [])
        )
        return f"<h{level}>{text}</h{level}>"
    
    def _bullet_to_html(self, block: Dict) -> str:
        """Convert bulleted list item to HTML"""
        text = self._rich_text_to_html(
            block.get("bulleted_list_item", {}).get("rich_text", [])
        )
        return f"<li>{text}</li>"
    
    def _numbered_to_html(self, block: Dict) -> str:
        """Convert numbered list item to HTML"""
        text = self._rich_text_to_html(
            block.get("numbered_list_item", {}).get("rich_text", [])
        )
        return f"<li>{text}</li>"
    
    def _quote_to_html(self, block: Dict) -> str:
        """Convert quote block to HTML"""
        text = self._rich_text_to_html(block.get("quote", {}).get("rich_text", []))
        return f"<blockquote>{text}</blockquote>"
    
    def _code_to_html(self, block: Dict) -> str:
        """Convert code block to HTML"""
        code_data = block.get("code", {})
        text = self._rich_text_to_text(code_data.get("rich_text", []))
        language = code_data.get("language", "")
        return f"<pre><code class='language-{language}'>{escape(text)}</code></pre>"
    
    def _rich_text_to_html(self, rich_text: List[Dict]) -> str:
        """Convert Notion rich text array to HTML"""
        html_parts = []
        
        for text_obj in rich_text:
            content = escape(text_obj.get("plain_text", ""))
            annotations = text_obj.get("annotations", {})
            
            if annotations.get("bold"):
                content = f"<strong>{content}</strong>"
            if annotations.get("italic"):
                content = f"<em>{content}</em>"
            if annotations.get("code"):
                content = f"<code>{content}</code>"
            if annotations.get("strikethrough"):
                content = f"<s>{content}</s>"
            
            if text_obj.get("href"):
                content = f"<a href='{text_obj['href']}'>{content}</a>"
            
            html_parts.append(content)
        
        return "".join(html_parts)
    
    def _rich_text_to_text(self, rich_text: List[Dict]) -> str:
        """Convert Notion rich text array to plain text"""
        return "".join([t.get("plain_text", "") for t in rich_text])
    
    def extract_excerpt(self, html: str, max_length: int = 300) -> str:
        """
        Extract a clean excerpt from HTML content
        
        Args:
            html: HTML content
            max_length: Maximum character length
            
        Returns:
            Plain text excerpt
        """
        # Remove HTML tags
        text = re.sub(r"<[^>]+>", "", html)
        
        # Clean up whitespace
        text = re.sub(r"\s+", " ", text).strip()
        
        # Truncate at word boundary
        if len(text) <= max_length:
            return text
        
        truncated = text[:max_length].rsplit(" ", 1)[0]
        return truncated + "..."
    
    def generate_social_snippet(self, content: Dict, platform: str) -> str:
        """
        Generate platform-specific social media post
        
        Args:
            content: Content dictionary with title, body, url
            platform: twitter, linkedin, instagram, etc.
            
        Returns:
            Formatted social post
        """
        title = content.get("title", "")
        url = content.get("url", "")
        
        if platform == "twitter":
            max_length = 280 - len(url) - 2  # Account for " " and URL
            excerpt = self.extract_excerpt(content.get("body", ""), max_length - len(title) - 5)
            return f"{title}\n\n{excerpt}\n\n{url}"
        
        elif platform == "linkedin":
            excerpt = self.extract_excerpt(content.get("body", ""), 500)
            return f"{title}\n\n{excerpt}\n\nRead more: {url}"
        
        return f"{title} - {url}"


# Example usage:
#
# from utils.content_parser import ContentParser
# 
# parser = ContentParser()
# 
# # Convert Notion to HTML
# html = parser.notion_to_html(notion_blocks)
# 
# # Generate excerpt
# excerpt = parser.extract_excerpt(html, max_length=200)
# 
# # Generate social snippet
# tweet = parser.generate_social_snippet(
#     {"title": "...", "body": html, "url": "..."},
#     platform="twitter"
# )
