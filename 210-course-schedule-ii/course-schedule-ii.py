class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        from collections import deque
        nodes = {}
        order = []
        queue = deque()

        # setup the nodes
        for node_id in range(numCourses):
            nodes[node_id] = {'in': 0, 'out': set()}
        
        # setup up the edges , count in the incoming and the outgoing
        # so if its [0, 1] u need to take 1 first in order to take 0 so its 1 -> 0
        # 0 will have incoming and 1 will have outgoing 0
        for node_id, pre_id in prerequisites:
            nodes[node_id]['in'] += 1
            nodes[pre_id]['out'].add(node_id)

        # now we check for all the keys and add to the queue if has no dependencies
        # build the initial queue
        for node_id in nodes.keys():
            # add all the courses with no prequisites
            if nodes[node_id]['in'] == 0:
                queue.append(node_id)
        
        while queue:
            # every course in the queue is ready, so take one and mark it as finished
            node_id = queue.popleft()
            order.append(node_id)

            # which courses were waiting for the one we just finished?
            for outgoing_id in nodes[node_id]['out']:
                nodes[outgoing_id]['in'] -= 1  # one fewer prerequisite left

                # a course might need several prerequisites, so only add it
                # to the queue when we've finished the last one
                if nodes[outgoing_id]['in'] == 0:
                    queue.append(outgoing_id)
            
        if len(order) == numCourses:
            return order
        else:
            return []