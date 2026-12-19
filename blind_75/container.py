def container(height):
    maxarea = 0
    left = 0
    right = len(height)-1
    
    while left < right:
        width = right - left
        h = min(height[left], height[right])
        area = width * h
        if height[right] < height[left]:
            right = right - 1 
        else:
            left = left + 1
        maxarea = max(maxarea, area)
    return maxarea