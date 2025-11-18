"""
Step 2: Research using Tavily Search API
"""
from tavily import TavilyClient
import os
from typing import Dict


class VideoResearcher:
    def __init__(self, tavily_api_key: str = None):
        self.api_key = tavily_api_key or os.getenv("TAVILY_API_KEY")
        self.client = TavilyClient(api_key=self.api_key)
    
    def research(self, enhanced_idea: str, max_results: int = 5) -> Dict:
        """
        Research a topic using Tavily
        
        Args:
            enhanced_idea: Enhanced video idea
            max_results: Number of search results
            
        Returns:
            Dictionary with search results and summary
        """
        try:
            response = self.client.search(
                query=enhanced_idea,
                search_depth="basic",
                max_results=max_results,
                include_answer=True,
                include_raw_content=False
            )

            results = {
                "answer": response.get("answer", ""),
                "sources": [],
                "key_points": []
            }
            
            for item in response.get("results", []):
                results["sources"].append({
                    "title": item.get("title", ""),
                    "url": item.get("url", ""),
                    "content": item.get("content", "")[:200] 
                })
                
                if item.get("content"):
                    results["key_points"].append(item["content"][:150])
            
            return results
            
        except Exception as e:
            print(f"Error researching: {e}")
            return {
                "answer": "",
                "sources": [],
                "key_points": []
            }
    
    def format_research_summary(self, research_data: Dict) -> str:
        """Format research data for script generation"""
        summary = "Research Summary:\n\n"
        
        if research_data.get("answer"):
            summary += f"Overview: {research_data['answer']}\n\n"
        
        summary += "Key Points:\n"
        for i, point in enumerate(research_data.get("key_points", [])[:3], 1):
            summary += f"{i}. {point}\n"
        
        summary += "\nSources:\n"
        for source in research_data.get("sources", [])[:3]:
            summary += f"- {source['title']}: {source['url']}\n"
        
        return summary

