import pandas as pd

dataset = pd.read_csv('tic_domicilios_2025_individuos_base_de_microdados_v1.0.csv', sep=';')
dataset.columns = dataset.columns.str.strip()
dataFrame = pd.DataFrame(dataset)

print(dataFrame)