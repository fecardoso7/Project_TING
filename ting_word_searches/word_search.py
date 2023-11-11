def exists_word(word, instance):
    # Lists to store occurrences and data
    occurrences, data = list(), list()

    # Iterate through the instance
    for i in range(len(instance)):
        # Get the lines from the file in the instance
        iterable = instance.search(i)["linhas_do_arquivo"]

        # Iterate through each line in the file
        for sentence in iterable:
            # Check if the word exists in the line (case-insensitive)
            has_word = word.lower() in sentence.lower()

            # If the word exists, store the line number in occurrences
            if has_word:
                line = iterable.index(sentence)
                occurrences.append({
                    "linha": line + 1
                })

        # Store word, file name, and occurrences in data
        data.append({
            "palavra": word,
            "arquivo": instance.search(i)["nome_do_arquivo"],
            "ocorrencias": occurrences,
        })

    # Filter out items without occurrences
    result = [
        item
        for item in data
        if not len(item["ocorrencias"]) == 0
    ]

    return result


def search_by_word(word, instance):
    """Your implementation goes here"""
