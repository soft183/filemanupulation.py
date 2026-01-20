def count_words_in_file(filename):
    try:
        word_count = {}

        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        words = text.split()

        for word in words:
            word = word.lower()
            if word in word_count:
                word_count[word] += 1
            else:
                word_count[word] = 1

        print("\nWord Count (Alphabetical Order):")
        for word in sorted(word_count):
            print(word, ":", word_count[word])

    except FileNotFoundError:
        print("Error: File not found. Please check the file name and location.")

filename = input("Enter the filename (with extension): ")
count_words_in_file(filename)
