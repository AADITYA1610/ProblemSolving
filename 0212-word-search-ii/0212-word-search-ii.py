class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        # Build Trie
        trie = {}

        for word in words:
            node = trie
            for char in word:
                if char not in node:
                    node[char] = {}
                node = node[char]
            node["$"] = word

        rows = len(board)
        cols = len(board[0])
        result = []

        def dfs(r, c, parent):
            char = board[r][c]

            if char not in parent:
                return

            node = parent[char]

            # Check whether a complete word is found
            word = node.pop("$", None)
            if word:
                result.append(word)

            # Mark cell as visited
            board[r][c] = "#"

            # Explore four directions
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr = r + dr
                nc = c + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] != "#" and
                    board[nr][nc] in node):

                    dfs(nr, nc, node)

            # Restore original character
            board[r][c] = char

            # Remove exhausted Trie branches
            if not node:
                parent.pop(char)

        # Start DFS from every cell
        for r in range(rows):
            for c in range(cols):
                if board[r][c] in trie:
                    dfs(r, c, trie)

        return result