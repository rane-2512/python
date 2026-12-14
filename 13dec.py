
def deleteAllOccurrences(arr: List[int], X: int) -> List[int]:
    result = []

    for i in arr:
        if i != X:
            result.append(i)

    while len(result) < len(arr):
        result.append(0)

    return result
