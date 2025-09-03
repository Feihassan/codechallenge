# 📖 Magazine Project

This project models a simple publishing system with **Authors**, **Magazines**, and **Articles** in Python. It demonstrates object-oriented programming concepts and implements specific deliverables such as relationships and queries.

---

## 🚀 Features & Deliverables

### Author
- `__init__(self, name)` → Create an author with a name  
- `name` property → Must be `str`, >0 chars, cannot be changed after instantiation  
- `articles()` → Returns all articles by this author  
- `magazines()` → Returns unique magazines this author contributed to  
- `add_article(magazine, title)` → Creates a new article for this author in a magazine  
- `topic_areas()` → Returns categories of magazines this author contributed to  

### Magazine
- `__init__(self, name, category)` → Create a magazine with name and category  
- `name` property → Must be `str`, 2–16 chars, can be updated  
- `category` property → Must be `str`, >0 chars, can be updated  
- `articles()` → Returns all articles in this magazine  
- `contributors()` → Returns unique authors who have written for this magazine  
- `article_titles()` → Returns list of article titles in this magazine  
- `contributing_authors()` → Returns authors with more than 2 articles in this magazine  
- `top_publisher()` → Class method: returns the magazine with the most articles  

### Article
- `__init__(self, author, magazine, title)` → Create an article  
- `title` property → Must be `str`, 5–50 chars, cannot be changed after instantiation  
- `author` property → Must be an `Author` instance (can be changed)  
- `magazine` property → Must be a `Magazine` instance (can be changed)  

---

## 📂 Project Structure
# Magazine Project

This project implements three core classes: **Author**, **Magazine**, and **Article**. It models a publishing system where authors write articles for magazines. The project includes object relationships, properties, validation rules, and some aggregate methods.

---

## Project Structure

- `lib/models.py` → Contains the core class implementations (`Author`, `Magazine`, and `Article`).
- `lib/debug.py` → A demo script with sample objects and usage examples.
- `tests/author_test.py` → Tests for the `Author` class.
- `tests/article_test.py` → Tests for the `Article` class.
- `tests/magazine_test.py` → Tests for the `Magazine` class.
- `README.md` → Documentation for the project.

---

## Installation

1. Clone or download the project.
2. Navigate into the project folder:
   ```bash
   cd magazine_project
----
## Classes and Methods

### Author

- **`__init__(self, name)`**  
  Creates a new author with a name (string, non-empty). Name cannot change after creation.

- **`name` (property)**  
  Returns the author’s name.

- **`articles()`**  
  Returns a list of `Article` instances written by the author.

- **`magazines()`**  
  Returns a unique list of `Magazine` instances the author has contributed to.

- **`add_article(magazine, title)`**  
  Creates a new `Article` associated with this author and the given magazine.

- **`topic_areas()`**  
  Returns a unique list of categories of magazines the author has contributed to.  
  Returns `None` if the author has not written any articles.

---

### Magazine

- **`__init__(self, name, category)`**  
  Creates a magazine with a name (2–16 chars) and a category (non-empty string).

- **`name` (property, settable)**  
  Get or set the magazine’s name.

- **`category` (property, settable)**  
  Get or set the magazine’s category.

- **`articles()`**  
  Returns a list of all `Article` instances published in this magazine.

- **`contributors()`**  
  Returns a unique list of authors who have written for this magazine.

- **`article_titles()`**  
  Returns a list of article titles for this magazine.  
  Returns `None` if no articles exist.

- **`contributing_authors()`**  
  Returns a list of authors who have written more than 2 articles for this magazine.  
  Returns `None` otherwise.

- **`top_publisher()` (classmethod)**  
  Returns the magazine with the most articles.  
  Returns `None` if no articles exist.

---

### Article

- **`__init__(self, author, magazine, title)`**  
  Creates an article with an `Author`, `Magazine`, and a title (string between 5–50 chars).

- **`title` (property)**  
  Returns the article’s title. Cannot be changed after creation.

- **`author` (property, settable)**  
  Returns or sets the article’s author. Must be an `Author` instance.

- **`magazine` (property, settable)**  
  Returns or sets the article’s magazine. Must be a `Magazine` instance.

- **`all` (class variable)**  
  Tracks all created `Article` instances.
----
## License

This project is for **educational purposes** only.  
You are free to **use
----
## Author

**Feisal Abdi Hassan**  
Full Stack Developer  
📍 Nairobi, Kenya  
