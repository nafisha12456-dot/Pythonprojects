nested = [10, [20, 30], [40, [50, 60]], 70]
flat = []
def flatten(lst):
    for item in lst:
        if type(item) == list:
            flatten(item)
        else:
            flat.append(item)
flatten(nested)
print(flat)
