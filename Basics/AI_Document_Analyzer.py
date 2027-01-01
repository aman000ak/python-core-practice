# 1. Create a function to clean text.
# 2. Create a function to count words.
# 3. Create a function to find words longer than five characters.
# 4. Use map() to clean all documents.
# 5. Use filter() to select documents containing the word "AI".
# 6. Use reduce() to calculate the total number of words across all documents.
# 7. Store the results in a dictionary.
# 8. Print a report for each document.
import string
from functools import reduce

# Sample dataset of raw documents
documents = [
    "  AI is transforming modern healthcare and diagnostics!  ",
    "Python programming is super useful for data science.",
    "  Many daily applications now rely on AI tools and automation. ",
    "Cloud computing scales effortlessly across global servers.",
]


# 1. Create a function to clean text
def clean_text(text):
    # Convert to lowercase and remove punctuation
    no_punct = text.lower().translate(str.maketrans("", "", string.punctuation))
    # Normalize extra whitespace
    return " ".join(no_punct.split())


# 2. Create a function to count words
def count_words(text):
    return len(text.split())


# 3. Create a function to find words longer than five characters
def get_long_words(text):
    words = text.split()
    return list(filter(lambda word: len(word) > 5, words))


# 4. Use map() to clean all documents
cleaned_documents = list(map(clean_text, documents))

# 5. Use filter() to select documents containing the word "AI"
ai_documents = list(filter(lambda doc: "ai" in doc.split(), cleaned_documents))

# 6. Use reduce() to calculate the total number of words across all documents
total_words_all_docs = reduce(
    lambda total, doc: total + count_words(doc), cleaned_documents, 0
)

# 7. Store the results in a dictionary
results = {
    "total_documents": len(cleaned_documents),
    "total_words_across_all": total_words_all_docs,
    "ai_document_count": len(ai_documents),
    "ai_documents": ai_documents,
    "document_details": [
        {
            "id": idx + 1,
            "cleaned_text": doc,
            "word_count": count_words(doc),
            "long_words": get_long_words(doc),
            "contains_ai": "ai" in doc.split(),
        }
        for idx, doc in enumerate(cleaned_documents)
    ],
}

# 8. Print a report for each document
print("=" * 55)
print("DOCUMENT ANALYSIS REPORT")
print("=" * 55)
print(f"Total Documents Processed : {results['total_documents']}")
print(f"Total Words (All Docs)    : {results['total_words_across_all']}")
print(f"Documents Mentioning 'AI' : {results['ai_document_count']}")
print("=" * 55)

for doc_info in results["document_details"]:
    print(f"\nDocument #{doc_info['id']}")
    print(f"  Cleaned Text : {doc_info['cleaned_text']}")
    print(f"  Word Count   : {doc_info['word_count']}")
    print(f"  Contains 'AI': {'Yes' if doc_info['contains_ai'] else 'No'}")
    print(f"  Long Words   : {', '.join(doc_info['long_words']) or 'None'}")
