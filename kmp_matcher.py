def compute_lps_array(pattern):
    """
    Computes the Longest Prefix Suffix (LPS) array for the given pattern.
    The LPS array tells us how many characters to skip when a mismatch occurs.
    """
    m = len(pattern)
    lps = [0] * m
    length = 0  # length of the previous longest prefix suffix
    
    i = 1
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                # This is tricky. Consider the example "AAACAAAA"
                # and i = 7. The idea is similar to search step.
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps


def kmp_search(text, pattern):
    """
    KMP (Knuth-Morris-Pratt) algorithm for string matching.
    Searches for occurrences of a 'pattern' within a main 'text'.
    Returns a list of starting indices where the pattern is found.
    """
    n = len(text)
    m = len(pattern)
    
    if m == 0:
        return []
        
    lps = compute_lps_array(pattern)
    match_indices = []
    
    i = 0  # index for text
    j = 0  # index for pattern
    
    while (n - i) >= (m - j):
        if pattern[j] == text[i]:
            j += 1
            i += 1
            
        if j == m:
            # Found a match, record the starting index
            match_indices.append(i - j)
            # Use LPS to find the next possible match position
            j = lps[j - 1]
            
        elif i < n and pattern[j] != text[i]:
            # Mismatch after j matches
            if j != 0:
                # Skip characters based on LPS array
                j = lps[j - 1]
            else:
                i += 1
                
    return match_indices


if __name__ == "__main__":
    # Test cases representing a DNA sequence search
    patient_dna_sequence = "ATCGATCGGATCGTAATCGGATCG"
    marker_pattern = "ATCG"
    
    print(f"Searching for marker '{marker_pattern}' in DNA sequence:")
    print(patient_dna_sequence)
    print("-" * 40)
    
    indices = kmp_search(patient_dna_sequence, marker_pattern)
    
    print(f"Marker found at indices: {indices}")
    
    # Visualizing the matches
    for idx in indices:
        padding = " " * idx
        print(f"{padding}{marker_pattern} (at index {idx})")
