def only_truthy(**rest):
    dictionary = {}
    if rest is not None:
        for item in rest.items():
            if item[1]:
                dictionary['_' + item[0]] = item[1]
    return dictionary
