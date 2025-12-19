from model import AVLTree 


def min_value(tree) -> int | None:
        if tree.root is None:
            return None
        cur = tree.root
        while cur.left is not None:
            cur = cur.left
        return cur.key


t = AVLTree.from_iterable([10, 20, 30, 40, 50, 25, 5, 8, 1])
print(min_value(t))  