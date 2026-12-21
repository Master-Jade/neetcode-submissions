# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def h(r = None):
            if r is None:
                print("empty sub-tree")
                return [True, 0]
            else:
                print(f"examine the sub-tree with root value: {r.val}")
                height = 1 + max(h(r.left)[1], h(r.right)[1])
                if h(r.left)[0] and h(r.right)[0]:  
                    print("tree height: ", height)
                    return [(abs(h(r.left)[1] - h(r.right)[1]) <= 1), height]
                else:
                    return[False, height]
        return h(root)[0]
        