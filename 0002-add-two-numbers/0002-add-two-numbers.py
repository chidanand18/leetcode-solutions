class Solution(object):
    def addTwoNumbers(self, l1, l2):
        anchor = tail = ListNode(0)
        carry = 0
        while l1 or l2 or carry:
            carry += (l1.val if l1 else 0) + (l2.val if l2 else 0)
            tail.next = ListNode(carry % 10)
            tail, carry = tail.next, carry // 10
            l1, l2 = l1 and l1.next, l2 and l2.next
        return anchor.next


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna