import pandas as pd
from itertools import combinations
from collections import Counter

# Assuming your DataFrame is named "df"

def main():
    # Lee el archivo (ajusta la ruta y nombre)
    df = pd.read_excel(r"C:\Users\MAT_C\Desktop\U fidelitas\Data-warehouse-bases-de-datos-multidimensionales\Practica 4\raw-data-table.xlsx", sheet_name="Sheet1")
    print(df.head())  # Verifica que los datos se cargaron bien
    grouped_orders = df.groupby('Orden')['Producto'].apply(lambda x: list(x.unique())).reset_index()
    
    all_pairs = []
    for _, row in grouped_orders.iterrows():
        products = row['Producto']
        if len(products) >= 2:  
            # Generate all combinations of 2 (e.g., A-B, C-D, etc.)
            pairs = list(combinations(sorted(products), 2)) 
            all_pairs.extend(pairs)
            
    pair_counts = Counter(all_pairs)  
    top_pairs = pair_counts.most_common(3)  
    print("Top 3 pares vendidos juntos:")
    for i, (pair, count) in enumerate(top_pairs, 1):
        print(f"{i}. {pair[0]} y {pair[1]} → {count} veces")

if __name__ == "__main__":
    main()