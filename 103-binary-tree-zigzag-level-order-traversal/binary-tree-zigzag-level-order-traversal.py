# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
from typing import List, Optional

# LeetCode provides the TreeNode class.
class Solution:
    def zigzagLevelOrder(self, root: Optional["TreeNode"]) -> List[List[int]]:
        res = []
        queue = deque([root])

        while queue:
            # Take a snapshot of how many entries belong to this level.
            # Any children we add during the loop belong to the next level.
            queueLen = len(queue)
            level = []

            for _ in range(queueLen):
                node = queue.popleft()

                # Some children are None, so only collect values from real nodes.
                if node:
                    level.append(node.val)

                    # Always queue children from left to right.
                    # We handle the zigzag when the whole level is ready.
                    queue.append(node.left)
                    queue.append(node.right)

            # Skip an empty level, including when the root itself is None.
            if level:
                # len(res) tells us how many levels we've already saved.
                # The root is level 0, so levels 1, 3, 5, ... go right to left.
                if len(res) % 2 == 1:
                    level.reverse()  # Reverses this list in place

                res.append(level)

        return res