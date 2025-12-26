class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


def solution(root: TreeNode, q: TreeNode, p: TreeNode):
    if root in (None, p, q):
        return root

    left_result = solution(root.left, p, q)
    right_result = solution(root.right, p, q)

    if left_result and right_result:
        return root

    return left_result or right_result