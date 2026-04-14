def load_data():

    # using small dummy dataset instead of loading from huggingface
    # keeps things simple and avoids environment issues

    train_data = [
        {"question": "If you have 2 apples and get 3 more, how many apples do you have?", "answer": "5"},
        {"question": "A train has 10 passengers and 5 get off. How many remain?", "answer": "5"},
        {"question": "What is 7 plus 6?", "answer": "13"},
        {"question": "If a shop sells 4 items and then 6 more, total items sold?", "answer": "10"},
    ]

    test_data = [
        {"question": "What is 3 + 2?", "answer": "5"},
        {"question": "If you had 8 and lost 3, what remains?", "answer": "5"},
    ]

    return train_data, test_data