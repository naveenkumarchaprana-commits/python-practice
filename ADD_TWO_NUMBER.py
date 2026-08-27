class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """

        dummy = ListNode(0)
        current = dummy

        carry = 0

        while l1 or l2 or carry:

            # Current digits
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            # Add digits + carry
            total = x + y + carry

            # Current digit
            digit = total % 10

            # Carry for next digit
            carry = total // 10

            # Create new node
            current.next = ListNode(digit)
            current = current.next

            # Move to next nodes
            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        return dummy.next
