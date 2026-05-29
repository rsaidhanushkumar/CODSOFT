# Recommendation System

A simple command-line recommendation system built with Python. It suggests movies, books, and products based on the category selected by the user.

## Features

- Movie recommendations by genre
- Book recommendations by category
- Product recommendations by type
- Interactive menu-driven command-line interface
- No external dependencies required

## Project Structure

```text
.
├── recsys.py
└── README.md
```

## Requirements

- Python 3.x

## How to Run

Open a terminal in this project folder and run:

```bash
python recsys.py
```

If `python` does not work on your system, try:

```bash
python3 recsys.py
```

## How It Works

1. The program asks what type of recommendation you want:
   - Movies
   - Books
   - Products
2. You select a category from the available list.
3. The system displays recommended items for that category.
4. You can choose to get another recommendation or exit.

## Available Categories

### Movies

- Love
- Horror
- Thriller
- Action
- Comedy

### Books

- Romance
- Self Help
- Mystery
- Fantasy
- Technology

### Products

- Mobiles
- Laptops
- Headphones
- Watches
- Shoes

## Example

```text
========== RECOMMENDATION SYSTEM ==========
What do you want recommendations for?
1. Movies
2. Books
3. Products
4. Exit

Enter your choice 1-4: 1

Available Movies Categories:
1. Love
2. Horror
3. Thriller
4. Action
5. Comedy
```

## File Description

- `recsys.py`: Main Python file containing the recommendation data, menu functions, input handling, and program execution.

## Future Improvements

- Add more categories and recommendations
- Store recommendation data in a separate file
- Add a graphical user interface
- Allow users to search by keyword
- Improve input handling for more flexible answers
