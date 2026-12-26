import pandas as pd

df_raw = pd.read_csv(r'..\data\extracted\vgchartz-2024.csv')
df_raw.head()

df_raw.info()
df_raw.isna().sum()

df_processed = df_raw.copy()

df_processed = df_processed.drop(columns=['img', 'last_update'])
df_processed = df_processed.dropna(how='any')

#Format may vary according to input data
df_processed['release_date'] = pd.to_datetime(
    df_processed['release_date'],
    format='%Y-%m-%d'
)

df_processed.head()
df_processed.to_csv('../data/processed/processed_data.csv', index = False)