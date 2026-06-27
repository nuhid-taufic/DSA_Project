import collections
from needleman_wunsch import needleman_wunsch

class DNAQueueManager:
    def __init__(self):
        # Initialize a double-ended queue (deque) which is efficient for queue operations
        self.queue = collections.deque()
        
    def enqueue_samples(self, virus_samples):
        """
        Enqueues a list of predefined virus DNA sequences into the queue.
        """
        print("--- Enqueueing Virus Samples ---")
        for sample_id, sequence in enumerate(virus_samples, 1):
            sample_data = {"id": f"Virus-{sample_id}", "sequence": sequence}
            self.queue.append(sample_data)
            print(f"Enqueued: {sample_data['id']} -> {sample_data['sequence']}")
            
    def process_queue(self, patient_sequence):
        """
        Dequeues each sample one by one and processes it using the Needleman-Wunsch algorithm
        against a single patient's DNA sequence.
        """
        print(f"\n--- Starting Processing ---")
        print(f"Target Patient DNA Sequence: {patient_sequence}\n")
        
        while self.queue:
            # Dequeue the next sample in line (FIFO)
            current_sample = self.queue.popleft()
            virus_id = current_sample["id"]
            virus_seq = current_sample["sequence"]
            
            print(f"Dequeued and processing: {virus_id}")
            
            # Use the imported Needleman-Wunsch function to perform the comparison
            aligned_patient, aligned_virus, score, similarity = needleman_wunsch(patient_sequence, virus_seq)
            
            print(f"Patient Alignment: {aligned_patient}")
            print(f"Virus Alignment:   {aligned_virus}")
            print(f"Alignment Score:   {score}")
            print(f"Similarity:        {similarity:.2f}%")
            print("-" * 40)
            
        print("All samples processed. The queue is now empty.")


if __name__ == "__main__":
    # 1. Initialize the Queue Manager
    manager = DNAQueueManager()
    
    # 2. A predefined list of different virus DNA sequences
    predefined_virus_samples = [
        "GCATGCU",
        "GATTACA",
        "CATTAGA",
        "GACTACG",
        "TTACA"
    ]
    
    # 3. A single patient DNA sequence to test against
    target_patient_dna = "GATTACA"
    
    # 4. Enqueue the sequences
    manager.enqueue_samples(predefined_virus_samples)
    
    # 5. Simulate processing by dequeueing and comparing
    manager.process_queue(target_patient_dna)
