import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

# Import our previously written Custom DSA Modules
from needleman_wunsch import needleman_wunsch
from kmp_matcher import kmp_search
from virus_mutation_tree import VirusMutationTree
from dna_queue_processor import DNAQueueManager

@csrf_exempt
def analyze_dna(request):
    """
    API endpoint to process a patient's DNA string using the Needleman-Wunsch algorithm, 
    KMP string matching, and Graph data structures.
    """
    if request.method == 'POST':
        try:
            # Parse the JSON payload
            data = json.loads(request.body)
            patient_dna = data.get("patient_dna", "")
            marker_pattern = data.get("marker_pattern", "ATCG")  # Default marker
            
            if not patient_dna:
                return JsonResponse({"error": "No 'patient_dna' provided in the request body."}, status=400)
                
            # 1. Queue Data Structure & Needleman-Wunsch processing
            manager = DNAQueueManager()
            predefined_virus_samples = ["GCATGCU", "GATTACA", "CATTAGA", "GACTACG", "TTACA"]
            manager.enqueue_samples(predefined_virus_samples)
            
            alignment_results = []
            
            # Dequeue each sample one by one and process it to collect results for the JSON response
            while manager.queue:
                current_sample = manager.queue.popleft()
                virus_id = current_sample["id"]
                virus_seq = current_sample["sequence"]
                
                # Perform the DNA sequence alignment
                aligned_patient, aligned_virus, score, similarity = needleman_wunsch(patient_dna, virus_seq)
                
                alignment_results.append({
                    "virus_id": virus_id,
                    "virus_sequence": virus_seq,
                    "patient_alignment": aligned_patient,
                    "virus_alignment": aligned_virus,
                    "score": score,
                    "similarity_percentage": round(similarity, 2)
                })
                
            # 2. KMP Algorithm Pattern Matching
            # Finds exact indices where the marker pattern matches the patient DNA
            kmp_indices = kmp_search(patient_dna, marker_pattern)
            
            # 3. Virus Mutation Tree (Graph: BFS and DFS)
            # Setting up a mock tree based on our Graph class
            tree = VirusMutationTree()
            tree.add_mutation("Original-Strain", "Variant-A")
            tree.add_mutation("Variant-A", "Variant-A1")
            tree.add_mutation("Variant-A", "Variant-A2")
            tree.add_mutation("Variant-A2", "Variant-A2.1")
            tree.add_mutation("Original-Strain", "Variant-B")
            
            # Execute BFS to get directly related variants and their distances
            bfs_raw_results = tree.bfs_related_variants("Original-Strain")
            bfs_formatted = [{"strain": strain, "distance": dist} for strain, dist in bfs_raw_results]
            
            # Execute DFS to trace the deep mutation lineage to a specific strain
            dfs_lineage = tree.dfs_trace_lineage("Original-Strain", "Variant-A2.1")
            
            # Extract edges for frontend graph visualization
            edges = []
            for parent, children in tree.graph.items():
                for child in children:
                    edges.append({"from": parent, "to": child})
            
            # Construct the final JSON Response mapping
            response_payload = {
                "status": "success",
                "patient_dna": patient_dna,
                "analysis_results": {
                    "alignments_from_queue": alignment_results,
                    "pattern_matching": {
                        "algorithm": "KMP (Knuth-Morris-Pratt)",
                        "marker_searched": marker_pattern,
                        "match_indices": kmp_indices
                    },
                    "mutation_tree_analysis": {
                        "algorithm": "Graph BFS & DFS",
                        "edges": edges,
                        "related_variants_bfs": bfs_formatted,
                        "lineage_trace_dfs": dfs_lineage
                    }
                }
            }
            
            return JsonResponse(response_payload)
            
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON payload."}, status=400)
    else:
        return JsonResponse({"error": "Method not allowed. Please use POST."}, status=405)
