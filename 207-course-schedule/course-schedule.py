class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        # handle edge cases
        if numCourses < 1 or numCourses > 2000:
            return False
        
        from collections import deque
        nodes, order, queue = {}, [], deque()
        # for every node label in numCourses
        for node_id in range(numCourses):
            # add it to the dictionary and every node has in edges to it and a set of its outgoing nodes
            nodes[node_id] = {'in': 0, 'out': set()}
        for node_id, pre_id in prerequisites:
            # for every edge node_id means that an edge is going in to it and pre_id is the node that going to the node_id
            nodes[node_id]['in'] += 1
            nodes[pre_id]['out'].add(node_id) # add the node to its outgoing set
        for node_id in nodes.keys():
            # that means it has no dependencies
            if nodes[node_id]['in'] == 0:
                queue.append(node_id)
        while queue:
            node_id = queue.popleft()
            order.append(node_id)  # we can finish this course

            for outgoing_id in nodes[node_id]['out']:
                # we just finished one of this course's prerequisites
                nodes[outgoing_id]['in'] -= 1

                # once all its prerequisites are done, it's ready to take
                if nodes[outgoing_id]['in'] == 0:
                    queue.append(outgoing_id)

        return len(order) == numCourses
            
        