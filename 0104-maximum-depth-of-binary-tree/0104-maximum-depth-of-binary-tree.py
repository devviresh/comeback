# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        q = deque([None,root])
        res=1
        while q:
            cur= q.pop()
            if cur:
                if cur.left:
                    q.appendleft(cur.left)
                if cur.right:
                    q.appendleft(cur.right)
            elif q:
                res+=1
                q.appendleft(None)
        return res

        # return 1+ max(self.maxDepth(root.left), self.maxDepth(root.right))

        