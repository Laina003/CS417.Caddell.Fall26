
#include <iostream>
#include <string>
#include <stdexcept>
#include <limits>
using namespace std;

template <class type>
struct Node {
    type data;
    Node<type>* left;
    Node<type>* right;

    Node(type value) {
        data = value;
        left = nullptr;
        right = nullptr;
    }
};

template <class type>
class Tree {
private:
    Node<type>* root;

    Node<type>* copyTree(const Node<type>* node) {
        if (node == nullptr) {
            return nullptr;
        }

        Node<type>* temp = new Node<type>(node->data);
        temp->left = copyTree(node->left);
        temp->right = copyTree(node->right);

        return temp;
    }

    void clear(Node<type>* node) {
        if (node == nullptr) {
            return;
        }

        clear(node->left);
        clear(node->right);
        delete node;
    }

    void inorderHelper(Node<type>* node) {
        if (node != nullptr) {
            inorderHelper(node->left);
            cout << node->data << endl;
            inorderHelper(node->right);
        }
    }
    void preorderHelper(Node<type>* node) {
        if (node != nullptr) {
            cout << node->data << endl;
            preorderHelper(node->left);
            preorderHelper(node->right);
        }
    }
    void postorderHelper(Node<type>* node) {
        if (node != nullptr) {
            postorderHelper(node->left);
            postorderHelper(node->right);
            cout << node->data << endl;
        }
    }

    Node<type>* deleteHelper(Node<type>* node, type key) {
        if (node == nullptr) {
            return nullptr;
        }

        if (key < node->data) {
            node->left = deleteHelper(node->left, key);
        }
        else if (key > node->data) {
            node->right = deleteHelper(node->right, key);
        }
        else {
            if (node->left == nullptr) {
                Node<type>* temp = node->right;
                delete node;
                return temp;
            }

            if (node->right == nullptr) {
                Node<type>* temp = node->left;
                delete node;
                return temp;
            }

            Node<type>* temp = node->right;

            while (temp->left != nullptr) {
                temp = temp->left;
            }

            node->data = temp->data;
            node->right = deleteHelper(node->right, temp->data);
        }

        return node;
    }

public:
    Tree() {
        root = nullptr;
    }

    Tree(type value) {
        root = new Node<type>(value);
    }

    Tree(const Tree<type>& other) {
        root = copyTree(other.root);
    }

    Tree<type>& operator=(const Tree<type>& other) {
        if (this != &other) {
            Node<type>* temp = copyTree(other.root);
            clear(root);
            root = temp;
        }

        return *this;
    }

    ~Tree() {
        clear(root);
    }

    void insert(type key) {
        if (root == nullptr) {
            root = new Node<type>(key);
            return;
        }

        Node<type>* current = root;

        while (true) {
            if (key < current->data) {
                if (current->left == nullptr) {
                    current->left = new Node<type>(key);
                    return;
                }

                current = current->left;
            }
            else if (key > current->data) {
                if (current->right == nullptr) {
                    current->right = new Node<type>(key);
                    return;
                }

                current = current->right;
            }
            else {
                cout << "Card number already exists." << endl;
                return;
            }
        }
    }

    type find(type key) {
        Node<type>* current = root;

        while (current != nullptr) {
            if (key == current->data) {
                return current->data;
            }
            else if (key < current->data) {
                current = current->left;
            }
            else {
                current = current->right;
            }
        }

        throw runtime_error("Card not found.");
    }

    void remove(type key) {
        root = deleteHelper(root, key);
    }

    void inorder() {
        inorderHelper(root);
    }

    void preorder() {
        preorderHelper(root);
    }

    void postorder() {
        postorderHelper(root);
    }
};


class IndexCard {
public:
    int number;
    string keyword;
    string notes;

    IndexCard() {
        number = 0;
        keyword = "";
        notes = "";
    }


    IndexCard(int n, string k, string info) {
        number = n;
        keyword = k;
        notes = info;
    }

    bool operator<(const IndexCard& other) const {
        return number < other.number;
    }

    bool operator>(const IndexCard& other) const {
        return number > other.number;
    }

    bool operator==(const IndexCard& other) const {
        return number == other.number;
    }
};

ostream& operator<<(ostream& out, const IndexCard& card) {
    out << "Card Number: " << card.number << endl;
    out << "Keyword: " << card.keyword << endl;
    out << "Notes: " << card.notes << endl;

    return out;
}

int main() {
    Tree<IndexCard> cards;

    int choice = 0;
    int number;
    string keyword;
    string notes;

    do {
        cout << "\nINDEX CARD ORGANIZER" << endl;
        cout << "1. Add an index card" << endl;
        cout << "2. Search for an index card" << endl;
        cout << "3. Delete an index card" << endl;
        cout << "4. Display all index cards" << endl;
        cout << "5. Preorder traversal" << endl;
        cout << "6. Postorder traversal" << endl;
        cout << "7. Exit" << endl;

        cout << "\nEnter your choice: ";

        if (!(cin >> choice)) {
            cin.clear();
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
            cout << "Invalid choice." << endl;
            continue;
        }

        if (choice == 1) {
            cout << "Enter card number: ";

            if (!(cin >> number)) {
                cin.clear();
                cin.ignore(numeric_limits<streamsize>::max(), '\n');
                cout << "Invalid card number." << endl;
                continue;
            }

            cin.ignore(numeric_limits<streamsize>::max(), '\n');

            bool exists = false;

            try {
                cards.find(IndexCard(number, "", ""));
                exists = true;
            }
            catch (const runtime_error&) {
                exists = false;
            }

            if (exists) {
                cout << "Card number already exists." << endl;
            }
            else {
                cout << "Enter keyword: ";
                getline(cin, keyword);

                cout << "Enter notes: ";
                getline(cin, notes);

                IndexCard newCard(number, keyword, notes);
                cards.insert(newCard);

                cout << "Card added successfully!" << endl;
            }
        }
        else if (choice == 2) {
            cout << "Enter card number to search: ";

            if (!(cin >> number)) {
                cin.clear();
                cin.ignore(numeric_limits<streamsize>::max(), '\n');
                cout << "Invalid card number." << endl;
                continue;
            }

            try {
                IndexCard found = cards.find(
                    IndexCard(number, "", "")
                );

                cout << "\nCard Found!" << endl;
                cout << found << endl;
            }
            catch (const runtime_error& e) {
                cout << e.what() << endl;
            }
        }

        else if (choice == 3) {
            cout << "Enter card number to delete: ";

            if (!(cin >> number)) {
                cin.clear();
                cin.ignore(numeric_limits<streamsize>::max(), '\n');
                cout << "Invalid card number." << endl;
                continue;
            }

            try {
                cards.find(IndexCard(number, "", ""));
                cards.remove(IndexCard(number, "", ""));

                cout << "Card deleted successfully!" << endl;
            }
            catch (const runtime_error& e) {
                cout << e.what() << endl;
            }
        }

        else if (choice == 4) {
            cout << "\nAll Index Cards:" << endl;
            cards.inorder();
        }

        else if (choice == 5) {
            cout << "\nPreorder Traversal:" << endl;
            cards.preorder();
        }

        
        else if (choice == 6) {
            cout << "\nPostorder Traversal:" << endl;
            cards.postorder();
        }
        else if (choice == 7) {
            cout << "Exiting program..." << endl;
        }

        else {
            cout << "Invalid choice." << endl;
        }

    } while (choice != 7);

    return 0;
}

