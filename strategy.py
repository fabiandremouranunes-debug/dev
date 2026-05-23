from indicators import ema, rsi

def analyze(df):

    df["EMA20"] = ema(df["Close"], 20)

    df["EMA50"] = ema(df["Close"], 50)

    df["EMA200"] = ema(df["Close"], 200)

    df["RSI"] = rsi(df["Close"], 14)

    last = df.iloc[-1]

    score = 0

    if last["EMA20"] > last["EMA50"]:

        score += 25

    if last["EMA50"] > last["EMA200"]:

        score += 25

    if last["Close"] > last["EMA20"]:

        score += 25

    if 50 <= last["RSI"] <= 70:

        score += 25

    signal = "AGUARDAR"

    if score >= 75:

        signal = "COMPRA"

    elif score <= 25:

        signal = "VENDA"

    return signal, score