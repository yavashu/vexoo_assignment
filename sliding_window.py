def create_sliding_windows(text, window_size=2500, overlap=400):

    # tried a few values here, this seemed to work fine
    # overlap is kept so we don't lose context between chunks

    windows = []
    start = 0

    while start < len(text):
        end = start + window_size
        chunk = text[start:end]

        windows.append(chunk)

        # moving ahead but keeping some overlap
        start += (window_size - overlap)

    return windows