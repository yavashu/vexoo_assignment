from difflib import SequenceMatcher


def similarity(a, b):

    # using SequenceMatcher for a quick similarity check
    # not really semantic, but works fine for now

    return SequenceMatcher(None, a, b).ratio()


def retrieve(query, pyramid_data):

    # checking summary first since it usually gives the main idea quickly

    best_score = 0
    best_result = None

    for item in pyramid_data:

        levels = [
            item["summary"],
            " ".join(item["keywords"]),
            item["raw"]
        ]

        for level in levels:
            score = similarity(query.lower(), level.lower())

            if score > best_score:
                best_score = score
                best_result = level

    return best_result