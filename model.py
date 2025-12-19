from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Iterable, List


@dataclass
class AVLNode:
    key: int
    left: Optional["AVLNode"] = None
    right: Optional["AVLNode"] = None
    height: int = 1 


class AVLTree:
    def __init__(self) -> None:
        self.root: Optional[AVLNode] = None

    def insert(self, key: int) -> None:
        self.root = self._insert(self.root, key)

    def delete(self, key: int) -> None:
        self.root = self._delete(self.root, key)

    def contains(self, key: int) -> bool:
        return self._search(self.root, key) is not None

    def inorder(self) -> List[int]:
        out: List[int] = []
        self._inorder(self.root, out)
        return out

    def preorder(self) -> List[int]:
        out: List[int] = []
        self._preorder(self.root, out)
        return out

    def postorder(self) -> List[int]:
        out: List[int] = []
        self._postorder(self.root, out)
        return out

    @classmethod
    def from_iterable(cls, keys: Iterable[int]) -> "AVLTree":
        t = cls()
        for k in keys:
            t.insert(k)
        return t


    def _insert(self, node: Optional[AVLNode], key: int) -> AVLNode:
        if node is None:
            return AVLNode(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node

        self._update_height(node)
        return self._rebalance(node)

    def _delete(self, node: Optional[AVLNode], key: int) -> Optional[AVLNode]:
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            succ = self._min_node(node.right)
            node.key = succ.key
            node.right = self._delete(node.right, succ.key)

        self._update_height(node)
        return self._rebalance(node)

    def _search(self, node: Optional[AVLNode], key: int) -> Optional[AVLNode]:
        while node is not None:
            if key < node.key:
                node = node.left
            elif key > node.key:
                node = node.right
            else:
                return node
        return None


    def _rebalance(self, node: AVLNode) -> AVLNode:
        balance = self._balance_factor(node)

        if balance > 1:
            if self._balance_factor(node.left) < 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)            

        if balance < -1:
            if self._balance_factor(node.right) > 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)             

        return node

    def _rotate_left(self, x: AVLNode) -> AVLNode:
        y = x.right
        if y is None:
            return x 

        t2 = y.left

        y.left = x
        x.right = t2

        self._update_height(x)
        self._update_height(y)
        return y

    def _rotate_right(self, y: AVLNode) -> AVLNode:
        x = y.left
        if x is None:
            return y 

        t2 = x.right

    
        x.right = y
        y.left = t2

        self._update_height(y)
        self._update_height(x)
        return x

    def _height(self, node: Optional[AVLNode]) -> int:
        return node.height if node else 0

    def _update_height(self, node: AVLNode) -> None:
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _balance_factor(self, node: Optional[AVLNode]) -> int:
        if node is None:
            return 0
        return self._height(node.left) - self._height(node.right)

    def _min_node(self, node: AVLNode) -> AVLNode:
        cur = node
        while cur.left is not None:
            cur = cur.left
        return cur

    def _inorder(self, node: Optional[AVLNode], out: List[int]) -> None:
        if node is None:
            return
        self._inorder(node.left, out)
        out.append(node.key)
        self._inorder(node.right, out)

    def _preorder(self, node: Optional[AVLNode], out: List[int]) -> None:
        if node is None:
            return
        out.append(node.key)
        self._preorder(node.left, out)
        self._preorder(node.right, out)

    def _postorder(self, node: Optional[AVLNode], out: List[int]) -> None:
        if node is None:
            return
        self._postorder(node.left, out)
        self._postorder(node.right, out)
        out.append(node.key)
