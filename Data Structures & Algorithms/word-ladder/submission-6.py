class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        adj =defaultdict(list)
        q = deque([beginWord])
        visit = set([beginWord])
        wordList.append(beginWord)
        for w in wordList:
            for i in range(len(w)):
                nei = w[:i]+"*"+w[i+1:]
                adj[nei].append(w)
        res = 1
        while q:
            for k in range(len(q)):
                node = q.popleft()
                if node == endWord:
                    return res
                for i in range(len(node)):
                    nei = node[:i]+"*"+node[i+1:]
                    if nei in adj:
                        for j in adj[nei]:

                            if j not in visit:
                                q.append(j)
                                visit.add(j)

            res+=1
        return 0

