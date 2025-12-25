def count_words(text):
    "\"\"\"Подсчитывает количество слов в тексте\"\"\""
    words = text.split()
    return len(words)

def count_lines(text):
    "\"\"\"Подсчитывает количество строк в тексте\"\"\""
    lines = text.split('\n')
    return len(lines)

def count_characters(text):
    "\"\"\"Подсчитываем количество символов (без пробелов)\"\"\""
    return len(text.replace(" ", "").replace("\n", ""))
def text_statistics(text):
    """Полная статистика текста"""
    return {
        'words': count_words(text),
        'characters': count_characters(text),
        'sentiment': analyze_sentiment(text)
    }
