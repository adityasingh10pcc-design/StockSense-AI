
import pandas as pd


def create_features(data):

    df = data.copy()

    # ==========================================
    # 1. DAILY RETURNS
    # ==========================================

    df["daily_return"] = df["close"].pct_change()

    # ==========================================
    # 2. SIMPLE MOVING AVERAGES
    # ==========================================

    df["MA_5"] = df["close"].rolling(window=5).mean()
    df["MA_10"] = df["close"].rolling(window=10).mean()
    df["MA_20"] = df["close"].rolling(window=20).mean()

    # ==========================================
    # 3. EXPONENTIAL MOVING AVERAGES
    # ==========================================

    df["EMA_20"] = df["close"].ewm(
        span=20,
        adjust=False
    ).mean()

    df["EMA_50"] = df["close"].ewm(
        span=50,
        adjust=False
    ).mean()

    # ==========================================
    # 4. PRICE VOLATILITY
    # ==========================================

    df["volatility"] = df["daily_return"].rolling(
        window=5
    ).std()

    # ==========================================
    # 5. VOLUME INDICATORS
    # ==========================================

    df["volume_MA_5"] = df["volume"].rolling(
        window=5
    ).mean()

    df["volume_ratio"] = (
        df["volume"] / df["volume_MA_5"]
    )

    # ==========================================
    # 6. PREVIOUS CLOSING PRICES
    # ==========================================

    df["close_lag_1"] = df["close"].shift(1)
    df["close_lag_2"] = df["close"].shift(2)
    df["close_lag_3"] = df["close"].shift(3)

    # ==========================================
    # 7. RSI INDICATOR
    # ==========================================

    delta = df["close"].diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window=14).mean()
    avg_loss = loss.rolling(window=14).mean()

    relative_strength = (
        avg_gain / avg_loss.replace(0, float("nan"))
    )

    df["RSI"] = 100 - (
        100 / (1 + relative_strength)
    )

    # Handle periods with no losses or no gains
    df.loc[
        (avg_loss == 0) & (avg_gain > 0),
        "RSI"
    ] = 100

    df.loc[
        (avg_gain == 0) & (avg_loss > 0),
        "RSI"
    ] = 0

    df.loc[
        (avg_gain == 0) & (avg_loss == 0),
        "RSI"
    ] = 50

    # ==========================================
    # 8. MACD INDICATOR
    # ==========================================

    ema_12 = df["close"].ewm(
        span=12,
        adjust=False
    ).mean()

    ema_26 = df["close"].ewm(
        span=26,
        adjust=False
    ).mean()

    df["MACD"] = ema_12 - ema_26

    df["MACD_signal"] = df["MACD"].ewm(
        span=9,
        adjust=False
    ).mean()

    df["MACD_histogram"] = (
        df["MACD"] - df["MACD_signal"]
    )

    # ==========================================
    # 9. BOLLINGER BANDS
    # ==========================================

    bb_middle = df["close"].rolling(
        window=20
    ).mean()

    bb_std = df["close"].rolling(
        window=20
    ).std()

    df["BB_upper"] = bb_middle + (2 * bb_std)
    df["BB_lower"] = bb_middle - (2 * bb_std)

    # Relative position within the bands
    band_width = df["BB_upper"] - df["BB_lower"]

    df["BB_position"] = (
        (df["close"] - df["BB_lower"])
        / band_width.replace(0, float("nan"))
    )

    # ==========================================
    # 10. PRICE MOMENTUM
    # ==========================================

    df["momentum_5"] = df["close"].pct_change(
        periods=5
    )

    df["momentum_10"] = df["close"].pct_change(
        periods=10
    )

    # ==========================================
    # 11. NEXT DAY TARGETS
    # ==========================================

    df["target_price"] = df["close"].shift(-1)

    df["target_direction"] = (
        df["target_price"] > df["close"]
    ).astype(int)

    # ==========================================
    # 12. REMOVE INCOMPLETE VALUES
    # ==========================================

    df = df.replace(
        [float("inf"), float("-inf")],
        float("nan")
    )

    df = df.dropna()

    return df
