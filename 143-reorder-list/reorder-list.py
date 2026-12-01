# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if head is None:
            return

        # 1. Find where to split the list.
        slow = head
        fast = head

        # Fast moves two steps at a time, so slow moves halfway.
        # When the loop ends, slow is at the last node of the first half.
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        secondHalf = slow.next  # Save the start of the second half.
        slow.next = None        # Cut the link so we have two separate lists.

        # 2. Reverse the second half so we can take nodes from the back first.
        prev = None
        curr = secondHalf

        while curr:
            temp = curr.next  # Save where to go next before flipping the link.
            curr.next = prev  # Point the current node back to the previous one.
            prev = curr       # This node is now at the front of the reversed part.
            curr = temp       # Move to the next node we still need to reverse.

        secondHalf = prev  # prev now points to the start of the reversed half.
        firstHalf = head   # Start weaving from the original head.

        # 3. Insert one node from the second half after each node from the first.
        # The first half can have one extra node, so we stop when the second runs out.
        while secondHalf:
            # Save both next nodes so we can keep going after changing the links.
            nextFirst = firstHalf.next
            nextSecond = secondHalf.next

            # On the first pass, firstHalf and head point to the same node.
            # Changing firstHalf.next here also changes head.next.
            firstHalf.next = secondHalf
            secondHalf.next = nextFirst  # Link back to the rest of the first half.

            # Move both pointers to the next pair of nodes.
            firstHalf = nextFirst
            secondHalf = nextSecond

        # Time: O(n), since each pass visits at most n nodes.
        # Extra space: O(1), since we only use a fixed number of pointers.

        
        