#include <iostream>
using namespace std;

class Node
{
public:
    int value;
    Node *left;
    Node *right;

    Node(int val)
    {
        value = val;
        left = right = nullptr;
    }
};

class BST
{
public:
    Node *root;

    BST()
    {
        root = nullptr;
    }

    void insert(int value)
    {
        root = insertRec(root, value);
    }
    Node *insertRec(Node *node, int value)
    {
        if (node == nullptr)
        {
            node = new Node(value);
            return node;
        }
        if (value < node->value)
        {
            node->left = insertRec(node->left, value);
        }
        else if (value > node->value)
        {
            node->right = insertRec(node->right, value);
        }
        return node;
    }
    bool find(int value)
    {
        return findRec(root, value);
    }
    bool findRec(Node *node, int value)
    {
        if (node == nullptr)
        {
            return false;
        }
        if (node->value == value)
        {
            return true;
        }
        if (node->value > value)
        {
            return findRec(node->left, value);
        }
        if (node->value < value)
        {
            return findRec(node->right, value);
        }
        return false;
    }
    void inorder()
    {
        inorderRec(root);
        cout << endl;
    }
    void inorderRec(Node *node)
    {
        if (node != nullptr)
        {
            inorderRec(node->left);
            cout << node->value << " ";
            inorderRec(node->right);
        }
    }
};

int main()
{
    BST tree;
    tree.insert(40);
    tree.insert(23);
    tree.insert(54);
    tree.inorder();
    cout << tree.find(23) << endl;
    cout << tree.find(43) << endl;
    return 0;
}