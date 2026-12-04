# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        for i, node in enumerate(lists):
            if node != None:
                heapq.heappush(heap, (node.val, i))
        
        curr = head = ListNode()
        while heap:
            val, i = heapq.heappop(heap)
            curr.next = ListNode(val=val)
            curr = curr.next
            lists[i] = lists[i].next
            if lists[i] != None:
                heapq.heappush(heap, (lists[i].val, i))
        return head.next
