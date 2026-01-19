folder_hierarchy = {
    "name": "level 1 directory",
    "children": [
        {
            "name": "level 2 directory A",
            "children": [
                {"name": "level 3 directory A1", "children": []},
                {"name": "level 3 directory A2", "children": []},
            ],
        },
        {
            "name": "level 2 directory B",
            "children": [
                {"name": "level 3 directory B1", "children": []}
            ],
        },
        {
            "name": "level 2 directory C",
            "children": [
                {"name": "level 3 directory C1", "children": []},
                {"name": "level 3 directory C2", "children": []},
                {"name": "level 3 directory C3", "children": []},
            ],
        },
    ],
}

#ask teacher abt this, why return sometimes and other times not return? :()
def display(tree, depth): 
    if(depth == 0):
        print(tree["name"])
        depth+2
    for child in tree["children"]:
        print(depth * " " + child["name"])
        display(child, depth+1)


display(folder_hierarchy, 0)

# def display(tree, search_for, level):
#     if tree['value'] == search_for: #layer 0, hier zit een enkel child/value object (werkt dus alleen maar op 55)
#         return f"level: {level}"
#     else:
#         for (index, child) in enumerate(tree['children']): #layer1 - x niet in layer0? Ga kijken in het child object, zijn value gelijk aan search? 
#             if child['value'] == search_for: #gevonden in layer
#                 return level
#             else:
#                 result_for_child = display(child, search_for, level + f" index -> {index} ")
#                 if result_for_child:
#                     return result_for_child
#         return None