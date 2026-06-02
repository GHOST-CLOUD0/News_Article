import re
from collections import Counter

def count_specific_word(text: str, search_word: str) -> int:
    if not text or not search_word:
        return 0
    words = re.findall(r"\b\w+\b", text.lower())
    count = 0
    index = 0
    while index < len(words):
        if words[index] == search_word.lower():
            count += 1
        index += 1
    return count        



def identify_most_common_word(text: str) -> str:
        
    if not text.strip():
        return None
    else:
        words = re.findall(r"\b\w+\b", text.lower())
        most_common = Counter(words).most_common(1)
        return most_common[0][0] if most_common else None
    
      
    
def calculate_average_word_length(text: str) -> float:
    words = re.findall(r"\b\w+\b", text)
    if not words:
        return 0
    else:
        total_length = 0
        for word in words:
            total_length += len(word)
        return total_length / len(words)
    
    
def count_paragraphs(text: str) -> int:
    if not text.strip():
        return 1
    else:
        paragraph = [p for p in text.split("\n\n") if p.strip()]
        return len(paragraph)
           
def count_sentences(text: str) -> int:  
    if not text.strip():
        return 1
    else:
        sentences = re.split(r"[.!?]+", text)
        sentences = [s.strip() for s in sentences if s.strip()]
        return len(sentences)

def load_article(filename: str) -> str:
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


if __name__ == "__main__":
    article_text = load_article("news_article.txt")
    
    print("Specific word count:", count_specific_word(article_text, "the"))
    print("Most common word:", identify_most_common_word(article_text))
    print("Average word length:", calculate_average_word_length(article_text))
    print("Paragraph count:", count_paragraphs(article_text))
    print("Sentence count:", count_sentences(article_text))