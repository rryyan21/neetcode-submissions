class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        indegree = [0]*numCourses

        for course, prereq in prerequisites:
            adj[prereq].append(course)
            indegree[course] += 1

        q = collections.deque()

        for course in range(numCourses):
            if indegree[course] == 0:
                q.append(course)

        finished = 0

        while q:
            course = q.popleft()
            finished += 1 #when course popped off q it is finished

            for next_course in adj[course]:
                indegree[next_course] -= 1
                if indegree[next_course] == 0:
                    q.append(next_course)

        return finished == numCourses
