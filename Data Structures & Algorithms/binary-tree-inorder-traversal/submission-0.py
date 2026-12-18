# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        answer = []
        def rec(root):
            if root is None:
                return
            
            if root.left is not None:
                rec(root.left)
            answer.append(root.val)
            if root.right is not None:
                rec(root.right)
        rec(root)
        return answer