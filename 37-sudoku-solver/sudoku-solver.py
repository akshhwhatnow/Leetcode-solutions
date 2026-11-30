
class Solution:
    def solveSudoku(self, board):

        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9
        empty = []

        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    empty.append((i, j))
                else:
                    bit = 1 << (int(board[i][j]) - 1)
                    box = (i // 3) * 3 + (j // 3)

                    rows[i] |= bit
                    cols[j] |= bit
                    boxes[box] |= bit

        full = (1 << 9) - 1

        def solve(pos):

            if pos == len(empty):
                return True

            # Find the empty cell with the fewest choices
            best = pos
            min_count = 10

            for k in range(pos, len(empty)):
                r, c = empty[k]
                box = (r // 3) * 3 + (c // 3)

                available = full & ~(rows[r] | cols[c] | boxes[box])
                count = available.bit_count()

                if count < min_count:
                    min_count = count
                    best = k

                if count == 1:
                    break

            if min_count == 0:
                return False

            # Move the most constrained cell to current position
            empty[pos], empty[best] = empty[best], empty[pos]

            r, c = empty[pos]
            box = (r // 3) * 3 + (c // 3)

            available = full & ~(rows[r] | cols[c] | boxes[box])

            while available:
                bit = available & -available
                available -= bit

                num = str(bit.bit_length())
                board[r][c] = num

                rows[r] |= bit
                cols[c] |= bit
                boxes[box] |= bit

                if solve(pos + 1):
                    return True

                # Backtrack
                rows[r] ^= bit
                cols[c] ^= bit
                boxes[box] ^= bit
                board[r][c] = "."

            empty[pos], empty[best] = empty[best], empty[pos]

            return False

        solve(0)
