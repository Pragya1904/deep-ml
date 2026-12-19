def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """
    a,b,c,d = [*(item for row in matrix for item in row)]
    det =  a * d - b * c
    # print(det)
    if det == 0:
        return None
    
    inv_det = 1 / det
    new_mat = []
    new_mat.append([d * inv_det, -b * inv_det])
    new_mat.append([-c  * inv_det, a  * inv_det])
    return new_mat
    # Your code here
    pass