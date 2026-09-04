"""
Metadata Extractor
Extract and optimize SEO metadata from content
"""

import re
from typing import Dict, List, Optional
from collections import Counter


class MetadataExtractor:
    """
    Extract and generate SEO-optimized metadata
    """
    
    # Common stop words to exclude from keyword extraction
    STOP_WORDS = {
        "the", "be", "to", "of", "and", "a", "in", "that", "have", "i",
        "it", "for", "not", "on", "with", "he", "as", "you", "do", "at",
        "this", "but", "his", "by", "from", "they", "we", "say", "her", "she",
        "or", "an", "will", "my", "one", "all", "would", "there", "their", "what"
    }
    
    def __init__(self):
        pass
    
    def extract_metadata(self, content: Dict) -> Dict:
        """
        Extract all metadata from content
        
        Args:
            content: Dict with title, body (HTML), url
            
        Returns:
            Dict with meta_title, meta_description, keywords, og_tags
        """
        title = content.get("title", "")
        body_html = content.get("body", "")
        url = content.get("url", "")
        
        # Convert HTML to plain text
        body_text = self._html_to_text(body_html)
        
        return {
            "meta_title": self._generate_meta_title(title),
            "meta_description": self._generate_meta_description(body_text),
            "keywords": self._extract_keywords(title + " " + body_text),
            "og_title": title,
            "og_description": self._generate_meta_description(body_text, max_length=200),
            "og_type": "article",
            "og_url": url,
            "twitter_card": "summary_large_image",
            "twitter_title": title,
            "twitter_description": self._generate_meta_description(body_text, max_length=200),
            "canonical_url": url
        }
    
    def _html_to_text(self, html: str) -> str:
        """Strip HTML tags and return plain text"""
        # Remove script and style elements
        html = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", html, flags=re.DOTALL)
        
        # Remove HTML tags
        text = re.sub(r"<[^>]+>", " ", html)
        
        # Clean up whitespace
        text = re.sub(r"\s+", " ", text).strip()
        
        return text
    
    def _generate_meta_title(self, title: str, max_length: int = 60) -> str:
        """
        Generate SEO-optimized meta title
        
        Args:
            title: Original title
            max_length: Max characters (Google typically shows 50-60)
            
        Returns:
            Optimized meta title
        """
        # Add site name
        suffix = " | Saint Toba"
        max_title_length = max_length - len(suffix)
        
        if len(title) <= max_title_length:
            return title + suffix
        
        # Truncate at word boundary
        truncated = title[:max_title_length].rsplit(" ", 1)[0]
        return truncated + "..." + suffix
    
    def _generate_meta_description(self, text: str, max_length: int = 160) -> str:
        """
        Generate SEO-optimized meta description
        
        Args:
            text: Content text
            max_length: Max characters (Google typically shows 150-160)
            
        Returns:
            Optimized meta description
        """
        # Use first paragraph or sentence
        first_para = text.split("\n")[0] if "\n" in text else text
        
        # Truncate at word boundary
        if len(first_para) <= max_length:
            return first_para
        
        truncated = first_para[:max_length].rsplit(" ", 1)[0]
        return truncated + "..."
    
    def _extract_keywords(self, text: str, max_keywords: int = 10) -> List[str]:
        """
        Extract relevant keywords from text
        
        Args:
            text: Content text
            max_keywords: Maximum number of keywords to return
            
        Returns:
            List of keywords
        """
        # Convert to lowercase and split into words
        words = re.findall(r'\b[a-z]{3,}\b', text.lower())
        
        # Remove stop words
        words = [w for w in words if w not in self.STOP_WORDS]
        
        # Count frequency
        word_counts = Counter(words)
        
        # Return most common
        return [word for word, count in word_counts.most_common(max_keywords)]
    
    def generate_schema_markup(self, content: Dict, author: Dict) -> Dict:
        """
        Generate Schema.org JSON-LD markup for article
        
        Args:
            content: Content dict with title, body, url, publish_date
            author: Author dict with name, url
            
        Returns:
            Schema.org Article object
        """
        return {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": content.get("title", ""),
            "description": self._generate_meta_description(
                self._html_to_text(content.get("body", ""))
            ),
            "url": content.get("url", ""),
            "datePublished": content.get("publish_date", ""),
            "author": {
                "@type": "Person",
                "name": author.get("name", ""),
                "url": author.get("url", "")
            },
            "publisher": {
                "@type": "Organization",
                "name": "Saint Toba",
                "logo": {
                    "@type": "ImageObject",
                    "url": "https://sainttoba.com/logo.png"  # Update with actual logo
                }
            }
        }
    
    def validate_metadata(self, metadata: Dict) -> Dict:
        """
        Validate metadata against SEO best practices
        
        Returns:
            Dict with validation results and warnings
        """
        warnings = []
        
        # Check meta title length
        meta_title = metadata.get("meta_title", "")
        if len(meta_title) > 60:
            warnings.append(f"Meta title too long ({len(meta_title)} chars, should be <= 60)")
        elif len(meta_title) < 30:
            warnings.append(f"Meta title too short ({len(meta_title)} chars, should be 30-60)")
        
        # Check meta description length
        meta_desc = metadata.get("meta_description", "")
        if len(meta_desc) > 160:
            warnings.append(f"Meta description too long ({len(meta_desc)} chars, should be <= 160)")
        elif len(meta_desc) < 70:
            warnings.append(f"Meta description too short ({len(meta_desc)} chars, should be 70-160)")
        
        # Check for keywords
        keywords = metadata.get("keywords", [])
        if len(keywords) < 3:
            warnings.append("Too few keywords extracted (should have at least 3)")
        
        return {
            "valid": len(warnings) == 0,
            "warnings": warnings,
            "score": max(0, 100 - (len(warnings) * 20))  # Simple scoring
        }


# Example usage:
#
# from utils.metadata_extractor import MetadataExtractor
# 
# extractor = MetadataExtractor()
# 
# # Extract metadata
# metadata = extractor.extract_metadata({
#     "title": "How to Build Great Content",
#     "body": "<p>Content is king...</p>",
#     "url": "https://sainttoba.com/articles/great-content"
# })
# 
# # Validate
# validation = extractor.validate_metadata(metadata)
# if not validation["valid"]:
#     print("Warnings:", validation["warnings"])
