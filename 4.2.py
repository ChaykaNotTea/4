class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class BST(BinaryTree):
    def insert(self, val):
        if not self.root:
            self.root = TreeNode(val)
            return
        cur = self.root
        while True:
            if val < cur.val:
                if not cur.left:
                    cur.left = TreeNode(val)
                    return
                cur = cur.left
            else:
                if not cur.right:
                    cur.right = TreeNode(val)
                    return
                cur = cur.right
    def find(self, val):
        cur = self.root
        while cur:
            if val == cur.val: return cur
            cur = cur.left if val < cur.val else cur.right
        return None
    def delete(self, val):
        def del_node(node, val):
            if not node: return None
            if val < node.val:
                node.left = del_node(node.left, val)
            elif val > node.val:
                node.right = del_node(node.right, val)
            else:
                if not node.left: return node.right
                if not node.right: return node.left
                # Два потомка
                min_node = node.right
                while min_node.left: min_node = min_node.left
                node.val = min_node.val
                node.right = del_node(node.right, min_node.val)
            return node
        self.root = del_node(self.root, val)