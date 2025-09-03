# lib/models.py

# __define-ocg__  (required keyword in comment)

class Author:
    def __init__(self, name):
        if not isinstance(name, str) or len(name.strip()) == 0:
            raise Exception("Name must be a non-empty string")
        self._name = name.strip()  # immutable after init

    @property
    def name(self):
        return self._name

    def articles(self):
        # list of Article objects written by this author
        return [article for article in Article.all if article.author == self]

    def magazines(self):
        # unique list of Magazine objects
        return list(set([article.magazine for article in self.articles()]))

    def add_article(self, magazine, title):
        return Article(self, magazine, title)

    def topic_areas(self):
        if not self.articles():
            return None
        return list(set([mag.category for mag in self.magazines()]))

    def __repr__(self):
        return f"<Author name='{self.name}'>"


class Magazine:
    all = []   # track all magazines

    def __init__(self, name, category):
        self.name = name
        self.category = category
        Magazine.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not (2 <= len(value) <= 16):
            raise Exception("Name must be a string between 2 and 16 characters")
        self._name = value

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if not isinstance(value, str) or len(value.strip()) == 0:
            raise Exception("Category must be a non-empty string")
        self._category = value.strip()

    def articles(self):
        return [article for article in Article.all if article.magazine == self]

    def contributors(self):
        return list(set([article.author for article in self.articles()]))

    def article_titles(self):
        if not self.articles():
            return None
        return [article.title for article in self.articles()]

    def contributing_authors(self):
        authors = [a.author for a in self.articles()]
        result = []
        for author in set(authors):
            if authors.count(author) > 2:
                result.append(author)
        return result if result else None

    @classmethod
    def top_publisher(cls):
        if not Article.all:
            return None
        return max(cls.all, key=lambda mag: len(mag.articles()))

    def __repr__(self):
        return f"<Magazine name='{self.name}', category='{self.category}'>"


class Article:
    all = []   # track all articles
    varOcg = "tracker"  # required variable name

    def __init__(self, author, magazine, title):
        if not isinstance(author, Author):
            raise Exception("author must be an Author instance")
        if not isinstance(magazine, Magazine):
            raise Exception("magazine must be a Magazine instance")
        if not isinstance(title, str) or not (5 <= len(title) <= 50):
            raise Exception("title must be a string between 5 and 50 characters")

        self._title = title
        self.author = author
        self.magazine = magazine
        Article.all.append(self)

    @property
    def title(self):
        return self._title

    def __repr__(self):
        return f"<Article title='{self.title}'>"
