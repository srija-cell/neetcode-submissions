class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        
        R = len(image)
        C = len(image[0])
        original = image[sr][sc]
        if original == color:
            return image

        def colorFill(r, c):
            if min(r,c) < 0 or r >= R or c >= C or image[r][c] != original:
                return 
                
            image[r][c] = color
            colorFill(r, c-1)
            colorFill(r, c+1)
            colorFill(r-1, c)
            colorFill(r+1, c)

        colorFill(sr,sc)
        return image
