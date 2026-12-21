class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        orig = image[sr][sc]
        def fill(img, r, c):
            if min(r, c) < 0 or orig == color or r > len(image)-1 or c > len(image[0])-1 or img[r][c]!= orig :
                print(f"at ({r},{c}), stop.")
                return
            else:
                print(f"({r}, {c}) changed color")
                img[r][c] = color
                print("go down")
                fill(img, r+1, c) # down
                print("go up")
                fill(img, r-1, c) # up
                print("go left")
                fill(img, r, c-1) # left
                print("go right")
                fill(img, r, c+1) # right
            return img
        fill(image, sr, sc)
        return image