# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        # heap node.val, idx (to break the comparator), node
        # TC - O(L*N*logL)
        # SC - O(L)

        minHeap = []

        for i, ll in enumerate(lists):
            if ll:
                heapq.heappush(minHeap, (ll.val, i, ll))

        dummy = ListNode(-1, None)
        cur = dummy
        while minHeap:
            val, idx, node = heapq.heappop(minHeap)
            cur.next = node
            cur = node
            if node.next:
                heapq.heappush(minHeap, (node.next.val, idx, node.next))

        return dummy.next