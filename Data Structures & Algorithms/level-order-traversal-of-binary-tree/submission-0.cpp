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
    vector<vector<int>> levelOrder(TreeNode* root) {

        if(root==nullptr){
            return {};
        }
        std::queue<TreeNode*> queue;
        queue.push(root);
        vector<vector<int>> result;
        
        while(!queue.empty()){
            int lenq = queue.size();
            vector<int> res;
            for(int i=0; i < lenq; i++){
                TreeNode* node = queue.front();
                queue.pop();
                if(node->left){
                    queue.push(node->left);
                }
                if(node->right){
                    queue.push(node->right);
                }
              res.push_back(node->val);
            }
            result.push_back(res);
           
        }
return result;
        
    }
};
