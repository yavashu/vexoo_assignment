from ingestion.loader import load_document
from ingestion.sliding_window import create_sliding_windows
from ingestion.pyramid import build_pyramid
from ingestion.retriever import retrieve


def main():
    print("loading document...")

    text = load_document("sample.txt")

    print("splitting text into chunks...")
    text_chunks = create_sliding_windows(text)

    print("number of chunks:", len(text_chunks))

    # just checking what first chunk looks like

    if len(text_chunks) > 0:
        print("first chunk preview:", text_chunks[0][:100])

    pyramid_data = []

    for i, chunk in enumerate(text_chunks):
        print("processing chunk", i + 1)

        pyramid = build_pyramid(chunk)
        pyramid_data.append(pyramid)

    print("\nready to take queries\n")

    while True:
        query = input("ask something (type 'exit' to stop): ")

        if query.lower() == "exit":
            print("exiting...")
            break

        # calling retrieval function
        
        result = retrieve(query, pyramid_data)

        print("\nresult:")
        print(result)
        print("-" * 30)


if __name__ == "__main__":
    main()