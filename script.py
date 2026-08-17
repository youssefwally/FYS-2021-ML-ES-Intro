import pandas as pd
import numpy as np 

if __name__ == "__main__":
    # Create a sample DataFrame
    data = {
        'A': [1, 2, 3, 4],
        'B': [5, 6, 7, 8],
        'C': [9, 10, 11, 12]
    }
    df = pd.DataFrame(data)
    
    # Perform some operations
    df['D'] = df['A'] + df['B']
    df['E'] = np.sqrt(df['C'])
    
    print(df)