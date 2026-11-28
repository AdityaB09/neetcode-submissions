/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    int maxDepth(TreeNode* root) {

        if(!root){
            return 0;
        }

        queue<TreeNode*> qu;
        qu.push(root);
        int level = 0;
        while(!qu.empty()){
           
           int q = qu.size();
           for(int i=0; i<q;i++){
            TreeNode* node = qu.front();
qu.pop();

            if(node->left){
                qu.push(node->left);
            }
            if(node->right){
                qu.push(node->right);
            }

           }
           level+=1;
           
        }

        return level;

        
        
    }
};
