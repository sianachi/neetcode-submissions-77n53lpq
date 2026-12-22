/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     public int val;
 *     public TreeNode left;
 *     public TreeNode right;
 *     public TreeNode(int val=0, TreeNode left=null, TreeNode right=null) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
public class Solution {
    public List<int> PreorderTraversal(TreeNode root) {
       List<int> output = new List<int>(); 
       if (root == null) return output;

       Stack<TreeNode> processQueue = new Stack<TreeNode>();

        processQueue.Push(root);

       while (processQueue.Any())
       {
            TreeNode current = processQueue.Pop();

            output.Add(current.val);
            if (current.right != null) processQueue.Push(current.right);
            if (current.left != null) processQueue.Push(current.left);
            // Target the left
       } 

       return output;
    }
}