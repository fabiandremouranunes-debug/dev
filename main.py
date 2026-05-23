import yfinance as yf

from config import ATIVOS, TIMEFRAME, PERIODO

from strategy import analyze

print("\n===== SCANNER DE MERCADO =====\n")

resultados = []

for nome, ticker in ATIVOS.items():

    try:

        df = yf.download(

            ticker,

            period=PERIODO,

            interval=TIMEFRAME,

            progress=False,

            auto_adjust=True

        )

        if len(df) < 200:

            continue

        signal, score = analyze(df)

        preco = float(df["Close"].iloc[-1])

        resultados.append({

            "ativo": nome,

            "preco": preco,

            "sinal": signal,

            "score": score

        })

    except Exception as e:

        print(f"Erro em {nome}: {e}")

resultados.sort(key=lambda x: x["score"], reverse=True)

for r in resultados:

    print(f"\n{r['ativo']}")

    print(f"Preço: {r['preco']:.5f}")

    print(f"Sinal: {r['sinal']}")

    print(f"Score: {r['score']}/100")