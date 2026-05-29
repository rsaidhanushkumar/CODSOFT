# Recommendation System
# Movies, Books and Products recommendation based on user preference

recommendations = {
    "movies": {
        "love": [
            "Sita Ramam",
            "Geetha Govindam",
            "Tholi Prema",
            "96",
            "Dear Comrade",
            "Mr perfect",
            "Darling",
        ],
        "horror": [
            "Virupaksha",
            "Masooda",
            "Arundhati",
            "Kanchana",
            "The Conjuring",
            "Ganga",
            "kanchanna",
        ],
        "thriller": [
            "Drishyam",
            "Ratsasan",
            "Hit",
            "Vikram Vedha",
            "Goodachari"
        ],
        "action": [
            "RRR",
            "KGF",
            "Pushpa",
            "Baahubali",
            "Vikram"
            "salaar"
            "avengers endgame"
            "thor movies"
            "spider man"
        ],
        "comedy": [
            "Jathi Ratnalu",
            "DJ Tillu",
            "F2",
            "Mad",
            "Eega"
            "middle class"
        ]
    },

    "books": {
        "romance": [
            "The Fault in Our Stars",
            "It Ends With Us",
            "Pride and Prejudice",
            "Me Before You",
            "The Notebook"
        ],
        "self help": [
            "Atomic Habits",
            "The Power of Your Subconscious Mind",
            "Think and Grow Rich",
            "Rich Dad Poor Dad",
            "The 7 Habits of Highly Effective People"
        ],
        "mystery": [
            "The Da Vinci Code",
            "Gone Girl",
            "Sherlock Holmes",
            "The Silent Patient",
            "Murder on the Orient Express"
        ],
        "fantasy": [
            "Harry Potter",
            "The Hobbit",
            "Percy Jackson",
            "The Lord of the Rings",
            "A Game of Thrones"
        ],
        "technology": [
            "Clean Code",
            "Python Crash Course",
            "Artificial Intelligence: A Modern Approach",
            "Introduction to Algorithms",
            "Hands-On Machine Learning"
        ]
    },

    "products": {
        "mobiles": [
            "iPhone 15",
            "Samsung Galaxy S24",
            "OnePlus 12",
            "Google Pixel 8",
            "Nothing Phone 2"
        ],
        "laptops": [
            "MacBook Air M2",
            "Dell Inspiron",
            "HP Pavilion",
            "Lenovo IdeaPad",
            "Asus Vivobook"
        ],
        "headphones": [
            "Sony WH-1000XM5",
            "Boat Rockerz 550",
            "JBL Tune 760NC",
            "Noise Two",
            "OnePlus Bullets Wireless"
        ],
        "watches": [
            "Apple Watch",
            "Samsung Galaxy Watch",
            "Noise ColorFit",
            "Fire-Boltt Ninja",
            "Amazfit GTS"
        ],
        "shoes": [
            "Nike Air Max",
            "Adidas Ultraboost",
            "Puma Running Shoes",
            "Campus Sneakers",
            "Reebok Trainers"
        ]
    }
}


def show_main_menu():
    print("\n========== RECOMMENDATION SYSTEM ==========")
    print("What do you want recommendations for?")
    print("1. Movies")
    print("2. Books")
    print("3. Products")
    print("4. Exit")


def get_main_choice():
    choice = input("\nEnter your choice 1-4: ")

    if choice == "1":
        return "movies"
    elif choice == "2":
        return "books"
    elif choice == "3":
        return "products"
    elif choice == "4":
        return "exit"
    else:
        return None


def show_categories(selected_type):
    print(f"\nAvailable {selected_type.title()} Categories:")

    categories = list(recommendations[selected_type].keys())

    for i, category in enumerate(categories, start=1):
        print(f"{i}. {category.title()}")

    return categories


def recommend_items(selected_type, category):
    items = recommendations[selected_type][category]

    print("\n----------------------------------")
    print(f"Recommended {selected_type.title()} for {category.title()}:")
    print("----------------------------------")

    for i, item in enumerate(items, start=1):
        print(f"{i}. {item}")

    print("----------------------------------")


def main():
    while True:
        show_main_menu()
        selected_type = get_main_choice()

        if selected_type == "exit":
            print("\nThank you for using the Recommendation System!")
            break

        if selected_type is None:
            print("\nInvalid choice. Please enter 1, 2, 3 or 4.")
            continue

        categories = show_categories(selected_type)

        try:
            category_choice = int(input("\nSelect a category number: "))

            if category_choice < 1 or category_choice > len(categories):
                print("\nInvalid category number.")
                continue

            selected_category = categories[category_choice - 1]

            recommend_items(selected_type, selected_category)

        except ValueError:
            print("\nPlease enter a valid number.")

        again = input("\nDo you want another recommendation? yes/no: ").lower()

        if again != "yes":
            print("\nThank you for using the Recommendation System!")
            break


main()