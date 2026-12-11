# USEFUL FUNCTIONS

#Imports
from scipy.stats import kruskal
from scipy import stats
import numpy as np
import pandas as pd
import re

#wilcoxon rank-sum test

def wilcoxon_test(data_vector, labels):
    """
    Compara dois grupos independentes usando o teste de wilcoxon rank-sum test.
    Quando os dados não são normais.
    """
    # Limpar os NaNs
    mask = ~np.isnan(data_vector)
    clean_data = data_vector[mask]
    clean_labels = labels[mask]
    
    # Identificar os grupos
    unique_labels = np.unique(clean_labels)
    
    if len(unique_labels) != 2:
        return np.nan # Retorna NaN se não houver exatamente 2 grupos para comparar
        
    # Separar os dados
    group1 = clean_data[clean_labels == unique_labels[0]]
    group2 = clean_data[clean_labels == unique_labels[1]]
    
    # Calcular o P-value
    stat, p_val = stats.mannwhitneyu(group1, group2, alternative='two-sided')
    
    return p_val

#KRUSKAL-WALLIS

def kruskal_test(data_vector, labels):
    """
    Calcula o teste Kruskal-Wallis (p-value) para múltiplos grupos (alternativa não-paramétrica à ANOVA).
    """
    # Limpeza de NaNs
    mask = ~np.isnan(data_vector)
    clean_data = data_vector[mask]
    clean_labels = labels[mask]
    
    unique_labels = np.unique(clean_labels)
    
    # Verificar se temos grupos suficientes para comparar
    if len(unique_labels) < 2:
        return np.nan
    
    # Agrupar os dados por etiqueta
    groups = [clean_data[clean_labels == label] for label in unique_labels]

    # Verificar se todos os grupos têm pelo menos 1 elemento (para evitar erros matemáticos do SciPy)
    valid_groups = [g for g in groups if len(g) > 0]
    if len(valid_groups) < 2:
        return np.nan

    try:
        h_stat, p_val = kruskal(*valid_groups)
    except ValueError:
        return np.nan
    
    return p_val

# Função para formatar o P-value
def format_p(p):
    if pd.isna(p): return "N/A"
    if p < 0.001:return "p<0.001 ***"
    elif p < 0.01:return f"p={p:.3f} **"
    elif p < 0.05:return f"p={p:.3f} *"
    else:return f"p={p:.3f}"

#Função para formatar o nome das vias
def clean_pathway_name(name):
    name = str(name)
    # Remove database prefixes
    name = re.sub(r'^(KEGG_)', '', name, flags=re.IGNORECASE)
    
    # Remove useless suffixes
    name = re.sub(r'_Main_Pathway$', '', name, flags=re.IGNORECASE)
    name = re.sub(r'_Pathway$', '', name, flags=re.IGNORECASE) 
    
    # Replace underscores with spaces
    name = name.replace('_', ' ').strip()
    
    # Capitalize only the first letter
    if len(name) > 0:
        name = name[0].upper() + name[1:].lower()

    return name