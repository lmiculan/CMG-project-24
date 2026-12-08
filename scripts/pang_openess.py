import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def heaps_law(x, k, alpha):
    return k * x ** (-alpha)

def simulate_gene_accumulation(gene_matrix, num_simulations=100):
    num_genomes = gene_matrix.shape[1]
    total_genes_list = []
    
    for _ in range(num_simulations):
        permuted_indices = np.random.permutation(num_genomes)
        observed_genes = set()
        gene_counts = []
        
        for i in permuted_indices:
            observed_genes.update(np.where(gene_matrix[:, i] > 0)[0])
            gene_counts.append(len(observed_genes))
        
        total_genes_list.append(gene_counts)
    
    return np.mean(total_genes_list, axis=0)

def determine_pangenome_openness(gene_accumulation_curve):
    x_data = np.arange(1, len(gene_accumulation_curve) + 1)
    y_data = np.array(gene_accumulation_curve)
    
    popt, _ = curve_fit(heaps_law, x_data, y_data, p0=[1000, 0.5])
    k, alpha = popt
    
    plt.figure(figsize=(8, 6))
    plt.scatter(x_data, y_data, label='Observed', color='blue')
    plt.plot(x_data, heaps_law(x_data, *popt), label=f"Heaps' Law Fit (α={alpha:.2f})", color='red')
    plt.xlabel("Number of Genomes")
    plt.ylabel("Total Unique Genes")
    plt.legend()
    plt.title("Pangenome Analysis: Open vs Closed")
    plt.show()
    
    return alpha, "Open" if alpha < 1 else "Closed"

# Example Usage
# gene_matrix should be a binary NumPy array (rows: genes, columns: genomes)
# Example: gene_matrix[i, j] = 1 if gene i is present in genome j, else 0

def main():
    # Simulate a random binary gene presence-absence matrix for 50 genomes, 5000 genes
    
    # Load the CSV file correctly
    file_path = "roary_out/presence_absence_matrix.csv"
    df = pd.read_csv(file_path, index_col=0)

    # Convert to a NumPy matrix, ensuring values are integers
    gene_matrix = df.astype(int).values

    print(gene_matrix.shape) 
    gene_accumulation_curve = simulate_gene_accumulation(gene_matrix)
    alpha, openness = determine_pangenome_openness(gene_accumulation_curve)
    
    print(f"Estimated alpha: {alpha:.2f}")
    print(f"Pangenome Status: {openness}")

if __name__ == "__main__":
    main()
