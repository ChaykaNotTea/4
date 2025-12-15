class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class BinaryTree:
    def __init__(self, root=None):
        self.root = root

    def preorder(self):
        result = []

        def helper(node):
            if not node: return
            result.append(node.val)
            helper(node.left)
            helper(node.right)

        helper(self.root)
        return result

    def inorder(self):
        result = []

        def helper(node):
            if not node: return
            helper(node.left)
            result.append(node.val)
            helper(node.right)

        helper(self.root)
        return result

    def bfs(self):
        if not self.root: return []
        result, queue = [], [self.root]
        while queue:
            node = queue.pop(0)
            result.append(node.val)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        return result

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

class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, val):
        self.heap.append(val)
        i = len(self.heap) - 1
        while i > 0:
            p = (i - 1) // 2
            if self.heap[i] <= self.heap[p]: break
            self.heap[i], self.heap[p] = self.heap[p], self.heap[i]
            i = p

    def extract_max(self):
        if not self.heap: return None
        mx = self.heap[0]
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            i = 0
            while True:
                l, r = 2 * i + 1, 2 * i + 2
                largest = i
                if l < len(self.heap) and self.heap[l] > self.heap[largest]:
                    largest = l
                if r < len(self.heap) and self.heap[r] > self.heap[largest]:
                    largest = r
                if largest == i: break
                self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
                i = largest
        return mx

    def get_max(self):
        return self.heap[0] if self.heap else None
