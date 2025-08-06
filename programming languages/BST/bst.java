package BST;

class Node {
    int value;
    Node left, right;

    public Node(int value) {
        this.value = value;
        left = right = null;
    }
}

class BST {
    Node root;

    public BST() {
        root = null;
    }

    public void insert(int value) {
        root = insertRec(root, value);
    }

    public Node insertRec(Node root, int value) {
        if (root == null) {
            root = new Node(value);
            return root;
        }
        if (value < root.value) {
            root.left = insertRec(root.left, value);
        } else if (value > root.value) {
            root.right = insertRec(root.right, value);
        }
        return root;
    }

    public boolean find(int value) {
        return findRec(root, value);
    }

    public boolean findRec(Node root, int value) {
        if (root == null) {
            return false;
        }
        if (root.value == value) {
            return true;
        }
        if (value < root.value) {
            return findRec(root.left, value);
        } else {
            return findRec(root.right, value);
        }
    }

    public void inorder() {
        inorderRec(root);
        System.out.println();
    }

    public void inorderRec(Node root) {
        if (root != null) {
            inorderRec(root.left);
            System.out.println(root.value + " ");
            inorderRec(root.right);
        }
    }

    public static void main(String[] args) {
        BST tree = new BST();
        tree.insert(15);
        tree.insert(1);
        tree.insert(14);
        tree.insert(12);
        tree.insert(20);
        tree.insert(25);
        tree.inorder();
        System.out.println(tree.find(14));
        System.out.println(tree.find(100));

    }
}