# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        p_ancestors, q_ancestors = [root], [root]
        p_set, q_set = set(), set()
        curr = root
        # find p
        while True:
            if curr.val > p.val:
                curr = curr.left
            elif curr.val < p.val:
                curr = curr.right
            else:
                break
            p_ancestors.append(curr)
            p_set.add(curr.val)
        # find q
        curr = root
        while True:
            if curr.val > q.val:
                curr = curr.left
            elif curr.val < q.val:
                curr = curr.right
            else:
                break
            q_ancestors.append(curr)
            q_set.add(curr.val)

        if len(p_ancestors) > len(q_ancestors):
            for node in q_ancestors[::-1]:
                if node.val in p_set:
                    return node
        else:
            for node in p_ancestors[::-1]:
                if node.val in q_set:
                    return node
        return root