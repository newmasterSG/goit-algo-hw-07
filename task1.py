from model import AVLTree 

def max_value(tree) -> int | None:
        if tree.root is None:
            return None
        cur = tree.root
        while cur.right is not None:
            cur = cur.right
        return cur.key


t = AVLTree.from_iterable([10, 20, 30, 40, 50, 25])
print(max_value(t))   