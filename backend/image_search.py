from ddgs import DDGS

def search_images(prompt):
    results = DDGS().images(prompt, max_results=5)
    if not results:
        return []

    return {
        "image": results[0]["image"],
        "source": results[0]["url"],
        "title": results[0]["title"]
    }
