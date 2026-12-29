
class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:

        result = []
        i = 0
        n = len(words)

        while i < n:

            line = []
            letters = 0

            # Step 1: Greedily select words for this line
            while i < n and letters + len(words[i]) + len(line) <= maxWidth:
                line.append(words[i])
                letters += len(words[i])
                i += 1

            # Step 2: Handle the last line or single-word line
            if i == n or len(line) == 1:
                text = " ".join(line)
                text += " " * (maxWidth - len(text))

            else:
                # Step 3: Distribute spaces evenly
                spaces = maxWidth - letters
                gaps = len(line) - 1

                space_each = spaces // gaps
                extra = spaces % gaps

                text = ""

                for j in range(gaps):
                    text += line[j]
                    text += " " * (space_each + (1 if j < extra else 0))

                text += line[-1]

            result.append(text)

        return result
