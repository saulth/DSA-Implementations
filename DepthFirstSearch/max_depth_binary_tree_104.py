# Time complexity O(n)
# Space complexity O(h) h: height of tree

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_depth(root: TreeNode | None) -> int:
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


# [3,9,20,null,null,15,7]
n15 = TreeNode(15, None, None)
n7 = TreeNode(7, None, None)
n20 = TreeNode(20, n15, n7)
n9 = TreeNode(9, None, None)
n3 = TreeNode(3, n9, n20)
print(max_depth(n3))