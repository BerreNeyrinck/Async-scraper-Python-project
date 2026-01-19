top_tree = {
    "children": [
        {"children": [], "value": 74},
        {
            "children": [
                {
                    "children": [
                        {"children": [], "value": 44},
                        {"children": [], "value": 35},
                        {"children": [], "value": 67},
                        {"children": [], "value": 66},
                    ],
                    "value": 60,
                },
                {
                    "children": [
                        {"children": [], "value": 21},
                        {"children": [], "value": 47},
                        {"children": [], "value": 71},
                    ],
                    "value": 36,
                },
                {
                    "children": [
                        {"children": [], "value": 25},
                        {"children": [], "value": 18},
                    ],
                    "value": 24,
                },
            ],
            "value": 89,
        },
        {
            "children": [
                {
                    "children": [
                        {"children": [], "value": 75},
                        {"children": [], "value": 73},
                    ],
                    "value": 36,
                },
                {
                    "children": [
                        {"children": [], "value": 55},
                        {"children": [], "value": 9},
                    ],
                    "value": 78,
                },
            ],
            "value": 80,
        },
        {
            "children": [
                {
                    "children": [
                        {"children": [], "value": 35},
                        {"children": [], "value": 26},
                        {"children": [], "value": 100},
                        {"children": [], "value": 75},
                        {"children": [], "value": 45},
                    ],
                    "value": 78,
                },
                {
                    "children": [
                        {"children": [], "value": 41},
                        {"children": [], "value": 45},
                    ],
                    "value": 9,
                },
                {
                    "children": [
                        {"children": [], "value": 40},
                        {"children": [], "value": 28},
                    ],
                    "value": 12,
                },
            ],
            "value": 9,
        },
    ],
    "value": 55,
}

def search(tree, search_for, level):
    if tree['value'] == search_for: #layer 0, hier zit een enkel child/value object (werkt dus alleen maar op 55)
        return f"level: {level}"
    else:
        for (index, child) in enumerate(tree['children']): #layer1 - x niet in layer0? Ga kijken in het child object, zijn value gelijk aan search? 
            if child['value'] == search_for: #gevonden in layer
                return level
            else:
                result_for_child = search(child, search_for, level + f" index -> {index} ")
                if result_for_child:
                    return result_for_child
        return None
            # else: #nee: roep functie opnieuw aan met als layer0 het child object
            #    return search(child, search_for, level +1)
        


res = search(top_tree, 28, "top level")

print(res)