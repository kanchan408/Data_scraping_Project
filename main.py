from scraper.blog_scraper import scrape_blog
from scraper.youtube_scraper import scrape_youtube
from scraper.pubmed_scraper import scrape_pubmed

def calculate_trust_score(source_type):

    if source_type == "youtube":
        return 0.7
    elif source_type == "blog":
        return 0.6
    elif source_type == "pubmed":
        return 0.95
    else:
        return 0.5

# Correct blog article
blog_url = "https://machinelearningmastery.com/what-is-machine-learning/"

# YouTube
video_id = "7eh4d6sabA0"

# Correct PubMed article
pubmed_url = "https://pubmed.ncbi.nlm.nih.gov/36753966/"

blog_data = scrape_blog(blog_url)
youtube_data = scrape_youtube(video_id)
pubmed_data = scrape_pubmed(pubmed_url)

# Add Trust Score
blog_data["trust_score"] = calculate_trust_score("blog")
youtube_data["trust_score"] = calculate_trust_score("youtube")
pubmed_data["trust_score"] = calculate_trust_score("pubmed")

print(blog_data)
print(youtube_data)
print(pubmed_data)


import json

all_data = [blog_data, youtube_data, pubmed_data]

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(all_data, f, indent=4, ensure_ascii=False)

print("Data saved to output.json")


def add_tags(content):

    text = " ".join(content).lower()

    tags = []

    if "machine learning" in text:
        tags.append("Machine Learning")

    if "data" in text:
        tags.append("Data Science")

    if "model" in text:
        tags.append("AI")

    return tags

blog_data["tags"] = add_tags(blog_data["content"])
youtube_data["tags"] = add_tags(youtube_data["content"])
pubmed_data["tags"] = ["Healthcare", "AI"]

