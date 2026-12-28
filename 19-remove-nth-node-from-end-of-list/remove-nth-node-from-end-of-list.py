from __future__ import annotations


class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if isinstance(n, bool) or not isinstance(n, int) or n < 1:
            raise ValueError("n must be a positive integer")

        fast = head
        for _ in range(n):
            if fast is None:
                raise ValueError("n exceeds the list length")
            fast = fast.next

        if fast is None:
            return head.next

        slow = head
        while fast.next is not None:
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next
        return head
