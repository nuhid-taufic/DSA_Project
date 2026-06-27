def needleman_wunsch(seq1, seq2, match=1, mismatch=-1, gap=-2):
    """
    Needleman-Wunsch algorithm for global sequence alignment.
    Returns the aligned sequences, the final score, and the similarity percentage.
    """
    n = len(seq1)
    m = len(seq2)
    
    # Initialize the scoring matrix
    score_matrix = [[0 for _ in range(m + 1)] for _ in range(n + 1)]
    
    # Initialize traceback matrix
    # 0 = Done, 1 = Diagonal (Match/Mismatch), 2 = Up (Gap in seq2), 3 = Left (Gap in seq1)
    traceback = [[0 for _ in range(m + 1)] for _ in range(n + 1)]
    
    # Fill the first row and first column with gap penalties
    for i in range(1, n + 1):
        score_matrix[i][0] = i * gap
        traceback[i][0] = 2 # Up
        
    for j in range(1, m + 1):
        score_matrix[0][j] = j * gap
        traceback[0][j] = 3 # Left
        
    # Fill the scoring matrix
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if seq1[i-1] == seq2[j-1]:
                diag_score = score_matrix[i-1][j-1] + match
            else:
                diag_score = score_matrix[i-1][j-1] + mismatch
                
            up_score = score_matrix[i-1][j] + gap
            left_score = score_matrix[i][j-1] + gap
            
            # Find the maximum score
            max_score = max(diag_score, up_score, left_score)
            score_matrix[i][j] = max_score
            
            # Record the move for traceback
            if max_score == diag_score:
                traceback[i][j] = 1 # Diagonal
            elif max_score == up_score:
                traceback[i][j] = 2 # Up
            else:
                traceback[i][j] = 3 # Left
                
    # Backtracking phase using a Stack
    stack = []
    i = n
    j = m
    
    # Trace the path from bottom-right to top-left
    while i > 0 or j > 0:
        if i > 0 and j > 0 and traceback[i][j] == 1:
            # Diagonal move (match or mismatch)
            stack.append((seq1[i-1], seq2[j-1]))
            i -= 1
            j -= 1
        elif i > 0 and (j == 0 or traceback[i][j] == 2):
            # Up move (gap in sequence 2)
            stack.append((seq1[i-1], '-'))
            i -= 1
        else:
            # Left move (gap in sequence 1)
            stack.append(('-', seq2[j-1]))
            j -= 1
            
    # Reconstruct the alignment by popping from the stack
    aligned_seq1 = ""
    aligned_seq2 = ""
    matches = 0
    total_length = len(stack)
    
    while stack:
        char1, char2 = stack.pop()
        aligned_seq1 += char1
        aligned_seq2 += char2
        if char1 == char2 and char1 != '-':
            matches += 1
            
    # Calculate similarity percentage based on alignment length
    similarity_percentage = (matches / total_length) * 100 if total_length > 0 else 0
    final_score = score_matrix[n][m]
    
    return aligned_seq1, aligned_seq2, final_score, similarity_percentage


if __name__ == "__main__":
    # Test cases
    seq1 = "GATTACA"
    seq2 = "GCATGCU"
    
    print("Aligning DNA sequences...")
    print(f"Sequence 1: {seq1}")
    print(f"Sequence 2: {seq2}")
    
    aligned1, aligned2, score, similarity = needleman_wunsch(seq1, seq2)
    
    print("\nResults:")
    print(f"Alignment 1: {aligned1}")
    print(f"Alignment 2: {aligned2}")
    print(f"Final Score: {score}")
    print(f"Similarity:  {similarity:.2f}%")
