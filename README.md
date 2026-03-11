# Heap Sort Implementation and Analysis

**Name:** Teddy Ronnie Kimani  
**Registration Number:** EB3/67248/23 

## 1. How Heap Sort Works (In-Depth Explanation)
Heap Sort is a highly efficient comparison-based sorting algorithm that uses a special data structure called a **Binary Heap**. 

To understand Heap Sort, you first need to understand how we look at the data. Even though our numbers are stored in a standard flat list (an array), Heap Sort visualizes this list as a **Complete Binary Tree**.
* The first item in the list is the root at the top of the tree.
* The next two items are its left and right "children".
* The next four items are the children of those children, and so on.
* Mathematically, if a parent is at index `i`, its left child is at index `2i + 1` and its right child is at index `2i + 2`.

The algorithm works in two main phases:

**Phase 1: Building the "Max Heap"**
A Max Heap is a strict rule applied to our tree: Every parent node must be greater than or equal to its children. 
The algorithm starts from the bottom of the tree (the last parent node) and works its way up to the root, checking this rule. If a parent is smaller than its child, they swap places. By the time it reaches the top, the absolute largest number in the entire list is guaranteed to be at the very top (the root/index 0).

**Phase 2: Extracting and Sorting**
Now that the largest number is at the top, the algorithm does something very clever:
1. It swaps the root (the largest number) with the very last number in the list. Now, the largest number is at the end of the list, exactly where it belongs in a sorted array!
2. It "locks" that last position so it won't be touched again.
3. Because we swapped a small number to the root, the Max Heap rule is now broken. The algorithm quickly pushes this small number down the tree (a process called `heapify`) to restore the Max Heap rule.
4. Once the Max Heap is restored, the second largest number is now at the root. We swap it to the second-to-last position, lock it, and repeat the process until the entire tree is emptied and the list is fully sorted.

## 2. Detailed Step-by-Step Demonstration
Let’s trace the exact behavior of our algorithm using a small list: `[4, 10, 3, 5, 1]`

*Current Indices:* `0:4`, `1:10`, `2:3`, `3:5`, `4:1`

**Phase 1: Build the Max Heap**
We start checking parents from the bottom up to ensure they are larger than their children.
* **Check parent at index 1 (value 10):** Its children are 5 and 1. 10 is already larger than both. No swap needed. List remains `[4, 10, 3, 5, 1]`.
* **Check parent at index 0 (value 4):** Its children are 10 and 3. The largest child is 10. Because 4 is smaller than 10, they swap.
  * *List becomes:* `[10, 4, 3, 5, 1]`.
  * *Chain reaction:* Since the 4 moved down to index 1, we must check its new children (5 and 1). 4 is smaller than 5, so they swap.
  * *List becomes:* `[10, 5, 3, 4, 1]`.
* **Phase 1 Complete!** The list is now a valid Max Heap. Notice the largest number (10) is at index 0.

**Phase 2: Extract and Sort**
* **Extraction 1:**
  * Swap the root (10) with the last item (1).
  * *List becomes:* `[1, 5, 3, 4, 10]`. (10 is now locked and sorted!)
  * The remaining active tree is `[1, 5, 3, 4]`. The root is 1, breaking the rule. We push it down: 1 swaps with its largest child (5). Then 1 swaps with its next largest child (4).
  * *Active tree becomes:* `[5, 4, 3, 1]`.
* **Extraction 2:**
  * Swap the new root (5) with the last active item (1).
  * *List becomes:* `[1, 4, 3, 5, 10]`. (5 and 10 are sorted!)
  * The active tree is `[1, 4, 3]`. We push the 1 down by swapping it with 4.
  * *Active tree becomes:* `[4, 1, 3]`.
* **Extraction 3:**
  * Swap the root (4) with the last active item (3).
  * *List becomes:* `[3, 1, 4, 5, 10]`. (4, 5, 10 are sorted!)
  * The active tree is `[3, 1]`. Root is 3, child is 1. Rule is satisfied. No swap needed.
* **Extraction 4:**
  * Swap the root (3) with the last active item (1).
  * *List becomes:* `[1, 3, 4, 5, 10]`. (3, 4, 5, 10 are sorted!)
  * The active tree is just `[1]`. Only one item is left, so the entire list is fully sorted!

## 3. Detailed Complexity Analysis

### 1. Time Complexity
The Time Complexity for the Best, Average, and Worst cases is all exactly **O(n log n)**.

Here is the mathematical reasoning behind why:
* **Building the Heap:** Mathematics proves that building the initial Max Heap from the bottom up takes **O(n)** time. This is because most nodes are at the bottom of the tree and don't need to travel far, so the total work scales linearly with the number of items (n).
* **Extracting Elements:** We have *n* elements to extract. Every time we extract an element, we place a small number at the top of the tree and "heapify" it downwards. The maximum distance a number can travel down the tree is equal to the height of the tree. For a binary tree with *n* elements, the height is *log n*. Therefore, a single heapify operation takes **O(log n)** time.
* **Total Time:** Since we perform an O(log n) operation *n* times, the extraction phase takes **O(n log n)** time.
* **Conclusion:** Adding the two phases together: O(n) + O(n log n) simplifies to a final, guaranteed time complexity of **O(n log n)**. Because the tree height is always strictly maintained, Heap Sort never degrades to O(n²) like Quick Sort or Bubble Sort can.

### 2. Space Complexity
The Space Complexity of our algorithm is **O(log n)**.

Here is why:
* **In-Place Sorting:** Heap Sort is an "in-place" algorithm. This means it sorts the data directly inside the original list you provided. It does not require creating a massive second list or copying data over, which saves a tremendous amount of computer memory.
* **Recursive Call Stack:** However, because the code we wrote uses recursion (the heapify function calls itself repeatedly to travel down the tree), the computer's processor needs to temporarily store each function call in memory (the call stack). Because the tree's maximum height is *log n*, the maximum number of recursive calls stacked up at any given time is *log n*. Therefore, the auxiliary space complexity is **O(log n)**. *(Note: If we had written heapify using a standard while loop instead of recursion, the space complexity would be an absolutely perfect O(1))*.

## 4. Experiment Results
I executed the algorithm on lists of various sizes populated with random integers to observe the real-world scaling of operations:

| List Size       | Comparisons          | Swaps |
|-----------------|----------------------|-------|
| 1               | 0                    | 0     |
| 2               | 1                    | 1     |
| 3               | 3                    | 3     |
| 4               | 7                    | 7     |
| 5               | 9                    | 8     |
| 10              | 35                   | 25    |
| 250             | 3211                 | 1778  |
| 999             | 16849                | 9086  |
| 9999            | 235568               | 124287|
| 89786           | 2682896              | 1399840|
| 789300          | 28539486             | 14784242|
| 1780000         | 68513674             | 35417117|