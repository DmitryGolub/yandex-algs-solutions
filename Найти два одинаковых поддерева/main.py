class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def solution(root: TreeNode):
    sums_nodes = {}

    def dfs(root: TreeNode):
        if root is None:
            return set()

        left_sum = dfs(root.left)
        right_sum = dfs(root.right)

        cur_sum = {root.val} | left_sum | right_sum

        if frozenset(cur_sum) not in sums_nodes:
            sums_nodes[frozenset(cur_sum)] = []
        sums_nodes[frozenset(cur_sum)].append(root)

        return cur_sum

    dfs(root)

    max_sum = 0
    result = []
    for cur_sum in sums_nodes:
        nodes = sums_nodes[cur_sum]
        if len(nodes) > 1:
            if max_sum < len(cur_sum):
                max_sum = len(cur_sum)
                result = nodes[:2]

    return result


root1 = TreeNode('a',
                left=TreeNode('b', left=TreeNode('c')),
                right=TreeNode('b', right=TreeNode('c')))

root2 = TreeNode('a',
                 left=TreeNode('b', left=TreeNode('c'), right=TreeNode('z')),
                 right=TreeNode('b', right=TreeNode('c'))
                 )

max_pair = solution(root2)

if max_pair:
    print("Вершины с равными поддеревьями:", max_pair)
