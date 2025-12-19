from model import AVLTree 


def sum_values(tree) -> int:
    def dfs(node) -> int:
        if node is None:
            return 0
        return node.key + dfs(node.left) + dfs(node.right)

    return dfs(tree.root)



t = AVLTree.from_iterable([10, 20, 30, 40, 50, 25, 5, 8, 1])
print(sum_values(t))  