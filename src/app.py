import pandas as pd

def read(path):
    dataset = pd.read_csv(path, sep=';')
    dataset.columns = dataset.columns.str.strip()
    dataFrame = pd.DataFrame(dataset)
    return dataFrame

def get_frequency_table(dataFrame, col_name):
    col = dataFrame[col_name]

    freq_col_table = pd.DataFrame({
        'Ni': col.value_counts(),
        'Fi': col.value_counts(normalize=True),
        '100Fi': col.value_counts(normalize=True) * 100,
    })

    freq_col_table.loc['Total'] = [
        freq_col_table['Ni'].sum(),
        freq_col_table['Fi'].sum(),
        freq_col_table['100Fi'].sum()
    ]
    return freq_col_table

def get_median(data_frame, col):
    return data_frame[col].median()

def get_mode(data_frame, col):
    return data_frame[col].mode()[0]

def app():
    data_frame = read('tic_domicilios_2025_individuos_base_de_microdados_v1.0.csv')
    
    # Frequency
    ## Region
    print('\nRegion Frequency Table')
    freq_region_col_table = get_frequency_table(data_frame, 'AREA')
    print(freq_region_col_table)
    print('\nRegion Legend\n1 = Urbana\n2 = Rural')

    ## Used Internet
    print('\nUsed Internet Frequency Table')
    freq_used_internet_col_table = get_frequency_table(data_frame, 'C1')
    print(freq_used_internet_col_table)
    print('\nUsed Internet Legend\n0 = Nao\n1 = Sim\n97= Nao sabe\n98 = Nao respondeu')

    ## Social Class 
    print('\nSocial Class Frequency Table')
    freq_social_class_table =  get_frequency_table(data_frame, 'CLASSE_2015')
    print(freq_social_class_table)
    print('\nSocial Class Legend\n1 = A\n2 = B\n3 = C\n4 = DE')

    # Dispersion Metrics 
    ## Median
    print('Region Median', get_median(data_frame, 'AREA'))
    print('Used Internet Median', get_median(data_frame, 'C1'))
    print('Social Class Median', get_median(data_frame, 'CLASSE_2015'))

    ## Mode
    print('Region Moda', get_mode(data_frame, 'AREA'))
    print('Used Internet Moda', get_mode(data_frame, 'C1'))
    print('Social Class Moda', get_mode(data_frame, 'CLASSE_2015'))

    ## Mean
    ### N/A
    

app()