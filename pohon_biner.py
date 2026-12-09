"""Implementasi pohon biner untuk hierarki layanan akademik."""


class Node:
    """Simpul pohon biner."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinaryTree:
    """Pohon biner dengan penyisipan level-order dan traversal."""

    def __init__(self):
        self.root = None

    def insert(self, value):
        """Sisipkan nilai pada posisi kosong pertama secara level-order."""
        new_node = Node(value)
        if self.root is None:
            self.root = new_node
            return
        queue = [self.root]
        while queue:
            current = queue.pop(0)
            if current.left is None:
                current.left = new_node
                return
            queue.append(current.left)
            if current.right is None:
                current.right = new_node
                return
            queue.append(current.right)

    def preorder(self):
        """Kembalikan traversal root-left-right."""
        result = []

        def visit(node):
            if node:
                result.append(node.value)
                visit(node.left)
                visit(node.right)

        visit(self.root)
        return result

    def inorder(self):
        """Kembalikan traversal left-root-right."""
        result = []

        def visit(node):
            if node:
                visit(node.left)
                result.append(node.value)
                visit(node.right)

        visit(self.root)
        return result

    def postorder(self):
        """Kembalikan traversal left-right-root."""
        result = []

        def visit(node):
            if node:
                visit(node.left)
                visit(node.right)
                result.append(node.value)

        visit(self.root)
        return result

    def height(self):
        """Hitung tinggi dalam jumlah simpul pada jalur terpanjang."""
        def measure(node):
            if node is None:
                return 0
            return 1 + max(measure(node.left), measure(node.right))

        return measure(self.root)


def build_academic_hierarchy():
    """Buat hierarki sintetis dengan sepuluh simpul."""
    tree = BinaryTree()
    for item in [
        "Akademik", "Registrasi", "Perkuliahan", "KRS", "Pembayaran",
        "Jadwal", "Nilai", "Tambah KRS", "Hapus KRS", "Cetak Bukti"
    ]:
        tree.insert(item)
    return tree


if __name__ == "__main__":
    tree = build_academic_hierarchy()
    print("PREORDER :", " -> ".join(tree.preorder()))
    print("INORDER  :", " -> ".join(tree.inorder()))
    print("POSTORDER:", " -> ".join(tree.postorder()))
    print("TINGGI   :", tree.height())
