import pandas as pd
import matplotlib.pyplot as plt

def read(path):
    dataset = pd.read_csv(path, sep=',')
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

def get_mean(data_frame, col):
    return data_frame[col].mean()

def get_median(data_frame, col):
    return data_frame[col].median()

def get_mode(data_frame, col):
    return data_frame[col].mode()[0]

def app():
    data_frame = read('Smartphone_Usage_And_Addiction_Analysis_7500_Rows.csv')
    
    # print(data_frame)
    # Qualitity Frequency Stress Level
    print('\nFrequency Stress Level')
    freq_stress_level_table = get_frequency_table(data_frame, 'stress_level')
    print(freq_stress_level_table)

    # Continuous Frequency Daily Screen Time Hours
    daily_screen_time_hours_col = data_frame['daily_screen_time_hours']

    bins = pd.cut(daily_screen_time_hours_col, bins=5)

    ni = bins.value_counts().sort_index()
    fi = bins.value_counts(normalize=True).sort_index()

    daily_screen_time_hours_table = pd.DataFrame({
        'Ni': ni,
        'Fi': fi,
        '100Fi': fi * 100
    })

    daily_screen_time_hours_table.loc['Total'] = [
        daily_screen_time_hours_table['Ni'].sum(),
        daily_screen_time_hours_table['Fi'].sum(),
        daily_screen_time_hours_table['100Fi'].sum()
    ]

    print(daily_screen_time_hours_table)


    # Metrics
    print('Dispertion metrics')
    daily_screen_time_hours_mean = get_mean(data_frame, 'daily_screen_time_hours')
    print('daily_screen_time_hours_mean', daily_screen_time_hours_mean)

    daily_screen_time_hours_median= get_median(data_frame, 'daily_screen_time_hours')
    print('daily_screen_time_hours_median', daily_screen_time_hours_median)

    daily_screen_time_hours_mode= get_mode(data_frame, 'daily_screen_time_hours')
    print('daily_screen_time_hours_mode', daily_screen_time_hours_mode)

    # Social Media Hours
    print('social media table frequency')
    social_media_hours_col_col = data_frame['social_media_hours']

    bins = pd.cut(social_media_hours_col_col, bins=5)

    ni = bins.value_counts().sort_index()
    fi = bins.value_counts(normalize=True).sort_index()

    social_media_hours_table = pd.DataFrame({
        'Ni': ni,
        'Fi': fi,
        '100Fi': fi * 100
    })

    social_media_hours_table.loc['Total'] = [
        social_media_hours_table['Ni'].sum(),
        social_media_hours_table['Fi'].sum(),
        social_media_hours_table['100Fi'].sum()
    ]

    print(social_media_hours_table)

    # Age
    print('Age table frequency')
    age_col = data_frame['age']

    bins = pd.cut(age_col, bins=5)

    ni = bins.value_counts().sort_index()
    fi = bins.value_counts(normalize=True).sort_index()

    age_col_table = pd.DataFrame({
        'Ni': ni,
        'Fi': fi,
        '100Fi': fi * 100
    })

    age_col_table.loc['Total'] = [
        age_col_table['Ni'].sum(),
        age_col_table['Fi'].sum(),
        age_col_table['100Fi'].sum()
    ]

    print(age_col_table)

    # Qualitity Frequency Stress Level
    print('\nAddiction Level')
    freq_stress_level_table = get_frequency_table(data_frame, 'addiction_level')
    print(freq_stress_level_table)
    
    # Bar Chart
    stress_level_col = data_frame['addiction_level']
    ni_chart = stress_level_col.value_counts()
    ni_chart.plot(kind='bar')
    plt.title('Addicition Bar Chart')
    plt.xlabel('Addicition Level')
    plt.ylabel('Frequency')

    plt.xticks(rotation=0)
    plt.show()

    # Pie Chart
    stress_level_col = data_frame['stress_level']

    ni = stress_level_col.value_counts()
    ni.plot(kind='pie', autopct='%1.1f%%')
    plt.title('Stress Level Pie Chart')
    plt.xlabel('Stress Levels')
    plt.ylabel('Frequency')

    plt.xticks(rotation=0)
    plt.show()

    # Histogram Daily Screen Time
    data_frame['daily_screen_time_hours'].plot(kind='hist', bins=10)

    plt.title('Daily Screen - Histogram Chart ')
    plt.xlabel('Hours per day')
    plt.ylabel('Frequency')

    plt.show()

    # Social Media
    data_frame['social_media_hours'].plot(kind='hist', bins=10)

    plt.title('Social Media Hours - Histogram Chart ')
    plt.xlabel('Hours per day')
    plt.ylabel('Frequency')

    plt.show()

    # Age
    data_frame['age'].plot(kind='hist', bins=10)

    plt.title('Age - Histogram Chart ')
    plt.xlabel('Age')
    plt.ylabel('Frequency')

    plt.show()

    
app()