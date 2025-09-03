# lib/debug.py

from models import Author, Magazine, Article

# Sample data
a1 = Author("Alice")
a2 = Author("Bob")

m1 = Magazine("TechWorld", "Technology")
m2 = Magazine("HealthLife", "Health")

art1 = Article(a1, m1, "AI in 2025")
art2 = Article(a1, m1, "The Future of Python")
art3 = Article(a1, m2, "Wellness Trends")
art4 = Article(a2, m1, "Cybersecurity Basics")

# Demonstrate functionality
print("\n--- Authors ---")
print(a1)
print(a2)

print("\n--- Magazines ---")
print(m1)
print(m2)

print("\n--- Articles ---")
print(Article.all)

print("\n--- Author Methods ---")
print("a1.articles():", a1.articles())
print("a1.magazines():", a1.magazines())
print("a1.topic_areas():", a1.topic_areas())

print("\n--- Magazine Methods ---")
print("m1.articles():", m1.articles())
print("m1.contributors():", m1.contributors())
print("m1.article_titles():", m1.article_titles())
print("m1.contributing_authors():", m1.contributing_authors())
print("Magazine.top_publisher():", Magazine.top_publisher())
