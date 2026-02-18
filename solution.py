import pandas as pd
def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:

    allowed_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_"

    for char in new_column:
        if char not in allowed_chars:
            return pd.DataFrame([])

    for col in df.columns:
        for char in str(col):
            if char not in allowed_chars:
                return pd.DataFrame([])


    allowed_in_role = allowed_chars + "0123456789+-* "
    for char in role:
        if char not in allowed_in_role:
            return pd.DataFrame([])


    try:
        words_in_role = role.replace('+', ' ').replace('-',' ').replace('*',' ').split()


        for word in words_in_role:
            if not word.replace('.','',1).isdigit():
                if word not in df.columns:
                    return pd.DataFrame([])
        df_result = df.copy()
        df_result[new_column] = df.eval(role)

        return df_result
    except:
        return pd.DataFrame([])
