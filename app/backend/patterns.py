import json
from database import get_all_patterns

async def get_relevant_patterns(context: str = "", problem: str = "", tech_stack: list = []):
    """
    Get relevant architecture patterns from database based on context.
    Returns top 5 most relevant patterns.
    """
    all_patterns = await get_all_patterns()
    
    if not context and not problem and not tech_stack:
        # Return first 5 patterns if no filters
        return all_patterns[:5]
    
    # Simple keyword matching for MVP
    search_terms = (context + " " + problem + " " + " ".join(tech_stack)).lower()
    
    scored_patterns = []
    for pattern in all_patterns:
        score = 0
        
        # Check if any keywords match
        for keyword in pattern['keywords']:
            if keyword.lower() in search_terms:
                score += 2
        
        # Check name match
        if pattern['name'].lower() in search_terms:
            score += 3
        
        # Check description match
        if any(word in pattern['description'].lower() for word in search_terms.split()):
            score += 1
        
        if score > 0:
            scored_patterns.append((score, pattern))
    
    # Sort by score and return top 5
    scored_patterns.sort(reverse=True, key=lambda x: x[0])
    return [p[1] for p in scored_patterns[:5]]