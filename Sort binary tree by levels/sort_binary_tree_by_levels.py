def tree_by_levels(node):
    result = []
    if node:
        queue =[node]
        while queue:
            node = queue.pop(0)
            result.append(node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return result
