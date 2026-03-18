"""Research Tool - Fetches research papers from arXiv by relevance."""

import arxiv
from typing import List, Dict, Optional


def get_top_research_papers(topic: str, max_results: int = 5) -> List[Dict[str, Optional[str]]]:
    """
    Fetches top research papers from arXiv for a given topic.
    
    Args:
        topic (str): The research topic to search for on arXiv
        max_results (int): Maximum number of results to return (default: 5)
    
    Returns:
        List[Dict]: Papers with title, authors, published, summary, url, link_pdf
    """
    try:
        client = arxiv.Client()
        search = arxiv.Search(
            query=topic,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.Relevance,
            sort_order=arxiv.SortOrder.Descending
        )
        
        papers = []
        for result in client.results(search):
            papers.append({
                "title": result.title,
                "authors": ", ".join([author.name for author in result.authors]),
                "published": result.published.strftime("%Y-%m-%d"),
                "summary": result.summary.replace("\n", " ").strip(),
                "url": result.entry_id,
                "link_pdf": result.pdf_url if result.pdf_url else None
            })
        return papers
    except Exception as e:
        print(f"Error fetching papers from arXiv: {e}")
        return []
