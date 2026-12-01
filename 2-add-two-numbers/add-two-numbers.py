# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        result = ListNode()
        head = result
        list1 = l1
        list2 = l2
        carry = 0
        result_digit = 0

        while list1 or list2 or carry:
            if not list1 and list2:
                total = 0 + list2.val + carry
                list2 = list2.next
            elif list1 and not list2:
                total = list1.val + 0 + carry
                list1 = list1.next
            elif list1 and list2:
                total = list1.val + list2.val + carry
                list1 = list1.next
                list2 = list2.next
            else:
                total = 0 + 0 + carry
            carry = total // 10
            result_digit = total % 10
            result.val = result_digit
            if list1 or list2 or carry:
                result.next = ListNode()
                result = result.next
            
        
        return head




        