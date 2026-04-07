import pandas as pd
# Read dataset
dataset = pd.read_csv('tic_domicilios_2025_individuos_base_de_microdados_v1.0.csv', sep=';')
dataset.columns = dataset.columns.str.strip()
dataFrame = pd.DataFrame(dataset)

# Frequency table (Discrete variable)

## Region
print('\nRegion Frequency Table')
region_col = dataFrame['AREA']

freq_region_col_table = pd.DataFrame({
    'Ni': region_col.value_counts(),
    'Fi': region_col.value_counts(normalize=True),
    '100Fi': region_col.value_counts(normalize=True) * 100,
})

freq_region_col_table.loc['Total'] = [
    freq_region_col_table['Ni'].sum(),
    freq_region_col_table['Fi'].sum(),
    freq_region_col_table['100Fi'].sum()
]

print(freq_region_col_table)

print('\nRegion Legend\n1 = Urbana\n2 = Rural')

## Used Internet
print('\nUsed Internet Frequency Table')
used_internet_col = dataFrame['C1']

freq_used_internet_col_table = pd.DataFrame({
    'Ni': used_internet_col.value_counts(),
    'Fi': used_internet_col.value_counts(normalize=True),
    '100Fi': used_internet_col.value_counts(normalize=True) * 100,
})

freq_used_internet_col_table.loc['Total'] = [
    freq_used_internet_col_table['Ni'].sum(),
    freq_used_internet_col_table['Fi'].sum(),
    freq_used_internet_col_table['100Fi'].sum()
]

print(freq_used_internet_col_table)

print('\nUsed Internet Legend\n0 = Nao\n1 = Sim\n97= Nao sabe\n98 = Nao respondeu')

## Social Class 
print('\nSocial Class Frequency Table')
social_class = dataFrame['CLASSE_2015']

freq_social_class_table = pd.DataFrame({
    'Ni': social_class.value_counts(),
    'Fi': social_class.value_counts(normalize=True),
    '100Fi': social_class.value_counts(normalize=True) * 100,
})

freq_social_class_table.loc['Total'] = [
    freq_social_class_table['Ni'].sum(),
    freq_social_class_table['Fi'].sum(),
    freq_social_class_table['100Fi'].sum()
]

print(freq_social_class_table)
print('\nSocial Class Legend\n1 = A\n2 = B\n3 = C\n4 = DE')
