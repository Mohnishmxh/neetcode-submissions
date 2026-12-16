class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def build(row: int, col: int, length: int) -> 'Node':
            if length == 1:
                return Node(grid[row][col] == 1, True)
            
            half = length // 2
            top_left = build(row, col, half)
            top_right = build(row, col + half, half)
            bottom_left = build(row + half, col, half)
            bottom_right = build(row + half, col + half, half)
            
            if (
                top_left.isLeaf and top_right.isLeaf and
                bottom_left.isLeaf and bottom_right.isLeaf and
                top_left.val == top_right.val == bottom_left.val == bottom_right.val
            ):
                return Node(top_left.val, True)
            
            return Node(True, False, top_left, top_right, bottom_left, bottom_right)
        
        return build(0, 0, len(grid))