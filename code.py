
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:

    # Get the height of a node
    def get_height(self, node):
        if node is None:
            return 0
        return node.height

    # Calculate balance factor
    def get_balance(self, node):
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    # Right rotation
    def right_rotate(self, y):
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        y.height = 1 + max(self.get_height(y.left),
                          self.get_height(y.right))

        x.height = 1 + max(self.get_height(x.left),
                          self.get_height(x.right))

        return x

    # Left rotation
    def left_rotate(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        x.height = 1 + max(self.get_height(x.left),
                          self.get_height(x.right))

        y.height = 1 + max(self.get_height(y.left),
                          self.get_height(y.right))

        return y

    # Insert a new element
    def insert(self, root, key):

        # Step 1: Perform normal BST insertion
        if root is None:
            return Node(key)

        if key < root.key:
            root.left = self.insert(root.left, key)

        elif key > root.key:
            root.right = self.insert(root.right, key)

        else:
            return root

        # Step 2: Update height
        root.height = 1 + max(self.get_height(root.left),
                              self.get_height(root.right))

        # Step 3: Get balance factor
        balance = self.get_balance(root)

        # Step 4: Check and correct imbalance

        # Case 1: Left Left (LL)
        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)

        # Case 2: Right Right (RR)
        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)

        # Case 3: Left Right (LR)
        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # Case 4: Right Left (RL)
        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    # Display the tree using inorder traversal
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.key, end=" ")
            self.inorder(root.right)


# Main program
tree = AVLTree()
root = None

elements = [10, 20, 30, 40, 50, 25]

for element in elements:
    root = tree.insert(root, element)

print("AVL Tree after insertion:")
tree.inorder(root)
print()
