# Given a list of customer reviews, convert all reviews to lowercase and remove empty reviews.
# Method 1: Using a for Loop (Clear & Beginner-Friendly)
reviews = ["Great Product!", "", "  ", "Fast Delivery", "  Worth the price  ", ""]
cleaned_reviews = []
for review in reviews:
    cleaned = review.strip().lower()
    if cleaned:
        cleaned_reviews.append(cleaned)
print(cleaned_reviews)


# Method 2: Using List Comprehension (Shortest Pythonic Way)
cleaned_reviews = [review.strip().lower() for review in reviews if review.strip()]

print(cleaned_reviews)
