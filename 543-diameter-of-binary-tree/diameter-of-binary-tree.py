from __future__ import annotations


class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        diameter = 0
        heights = {}
        stack = [(root, False)]
        while stack:
            node, visited = stack.pop()
            if not visited:
                stack.append((node, True))
                if node.right is not None:
                    stack.append((node.right, False))
                if node.left is not None:
                    stack.append((node.left, False))
                continue

            left = heights.pop(id(node.left), 0) if node.left is not None else 0
            right = heights.pop(id(node.right), 0) if node.right is not None else 0
            diameter = max(diameter, left + right)
            heights[id(node)] = 1 + max(left, right)
        return diameter
