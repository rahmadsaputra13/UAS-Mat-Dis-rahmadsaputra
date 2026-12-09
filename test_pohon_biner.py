import unittest
from src.pohon_biner import BinaryTree, build_academic_hierarchy


class TestBinaryTree(unittest.TestCase):
    def test_empty_tree(self):
        tree = BinaryTree()
        self.assertEqual(tree.preorder(), [])
        self.assertEqual(tree.inorder(), [])
        self.assertEqual(tree.postorder(), [])
        self.assertEqual(tree.height(), 0)

    def test_single_node(self):
        tree = BinaryTree()
        tree.insert("A")
        self.assertEqual(tree.preorder(), ["A"])
        self.assertEqual(tree.height(), 1)

    def test_ten_nodes(self):
        tree = build_academic_hierarchy()
        self.assertEqual(len(tree.preorder()), 10)
        self.assertEqual(tree.height(), 4)

    def test_traversals(self):
        tree = BinaryTree()
        for value in ["A", "B", "C"]:
            tree.insert(value)
        self.assertEqual(tree.preorder(), ["A", "B", "C"])
        self.assertEqual(tree.inorder(), ["B", "A", "C"])
        self.assertEqual(tree.postorder(), ["B", "C", "A"])


if __name__ == "__main__":
    unittest.main()
