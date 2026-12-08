class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        old_to_new = {}
        current = head

        # First pass: Create a copy of every node
        while current:
            old_to_new[current] = Node(current.val)
            current = current.next

        current = head

        # Second pass: Connect next and random pointers
        while current:
            old_to_new[current].next = old_to_new.get(current.next)
            old_to_new[current].random = old_to_new.get(current.random)

            current = current.next

        return old_to_new[head]

# Time Complexity: O(n) - We traverse the linked list twice.
# Space Complexity: O(n) - The hashmap stores a copy of every node.