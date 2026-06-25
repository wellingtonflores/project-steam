# %%
import pandas as pd
from sqlalchemy import create_engine

# Lendo o arquivo usando a vírgula padrão, sem inventar índices automáticos
df = pd.read_csv("./data/games.csv", sep=",", index_col=False)

# %%

# Filtrando apenas as colunas que vão ser importantes
df_filtrado = df[
    [
        "AppID",
        "Name",
        "Estimated owners",
        "Price",
        "DiscountDLC count",
        "Average playtime two weeks",
        "Median playtime forever",
        "Median playtime two weeks",
        "Tags",
    ]
]

# %%
# Somando o número de linhas nulas em cada coluna
df_filtrado.isnull().sum()

# %%

df_filtrado = df_filtrado.dropna(subset="Name")
df_filtrado["Tags"] = df_filtrado["Tags"].fillna("Não Informado")
# %%


def normalizar_vendas_estimadas(row: str):
    row = row.split("-")

    primeiro_n = int(row[0].strip())
    segundo_n = int(row[1].strip())

    return int((primeiro_n + segundo_n) / 2)


df_filtrado["Estimated owners AVG"] = df_filtrado["Estimated owners"].apply(
    normalizar_vendas_estimadas
)
# %%
df_filtrado = df_filtrado.drop("Estimated owners", axis=1)
# %%
df_filtrado.head()
# %%
engine = create_engine("postgresql://postgres:a12345678@localhost:5432/steam_games")

df_filtrado.columns = [
    "app_id",
    "name",
    "price",
    "discount_count",
    "avg_playtime_2_weeks",
    "median_playtime_4ever",
    "median_playtime_2_weeks",
    "tags",
    "estimated_owners_avg",
]

print("Enviando dados para o banco... Aguarde um instante.")

df_filtrado.to_sql(name="steam_games", con=engine, if_exists="append", index=False)

print("Dados inseridos com sucesso no db")

# %%
