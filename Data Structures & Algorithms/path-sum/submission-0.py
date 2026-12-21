# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        def Sum(root):
            if root is None:
                print("root null, return []")
                return []
            else:
                print(f"at root value {root.val}")
                left_path = right_path = []
                if root.left is not None:
                    print("check left")
                    left_path = [root.val + x for x in Sum(root.left)]
                if root.right is not None:
                    print("check right")
                    right_path = [root.val + x for x in Sum(root.right)]
                print(f"left path: {left_path}")
                print(f"right path: {right_path}")
                output =  left_path + right_path
                if not output:
                    output = [root.val]
                print(f"Sum at this root: {output}")
                return output
        if targetSum in Sum(root):
            return True
        else:
            return False
        