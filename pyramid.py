def summarize(chunk):

    # just taking first 2 sentences for now
    # not super accurate but works fine for this

    sentences = chunk.split(".")
    return ".".join(sentences[:2])


def classify(summary):

    # basic keyword based classification
    # might improve this later if needed

    summary = summary.lower()

    if "data" in summary:
        return "Data"
    elif "model" in summary:
        return "AI/ML"
    elif "law" in summary:
        return "Legal"
    else:
        return "General"


def extract_keywords(text):

    # simple approach: split words and remove duplicates
    # avoiding external libs to keep things lightweight

    words = text.lower().split()

    unique_words = []
    for w in words:
        if w not in unique_words:
            unique_words.append(w)

    return unique_words[:10]


def build_pyramid(chunk):

    # building different layers one by one
    # keeping it simple so it's easy to tweak later

    summary = summarize(chunk)
    category = classify(summary)
    keywords = extract_keywords(summary)

    return {
        "raw": chunk,
        "summary": summary,
        "category": category,
        "keywords": keywords
    }