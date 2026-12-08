def check(p,q):

    if p == q == None:
        return True
    if p is None or q is None:
        return False
    if p.val != q.val:
        return False
    left_res = check (p.left, q.left)
    right_res = check(p.right, q.right)
    return left_res and right_res
        