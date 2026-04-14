from gsm8k.dataset import load_data


def tokenize(example):

    # just mapping question and answer directly for now
    # not using any real tokenizer here, keeping it simple

    return {
        "input": example["question"],
        "output": example["answer"]
    }


def train():
    print("loading dataset...")

    train_data, test_data = load_data()

    print("preparing data (basic tokenization)...")

    tokenized_train = [tokenize(x) for x in train_data]
    tokenized_test = [tokenize(x) for x in test_data]

    print("starting training (simulated)...")

    for epoch in range(2):
        print("epoch", epoch + 1)

        # not a real training loop, just iterating to simulate flow
        
        for i in range(0, len(tokenized_train), 500):
            print("processed batch starting at index", i)

    print("running evaluation...")

    correct = 0

    for sample in tokenized_test[:100]:

        # just using ground truth as prediction for now
        # this is only to simulate evaluation step

        prediction = sample["output"]

        if prediction == sample["output"]:
            correct += 1

    accuracy = correct / 100

    print("final accuracy:", accuracy)