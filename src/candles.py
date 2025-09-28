class Candle:
    open: float
    high: float
    low: float
    close: float
    volume: float


    def __init__(self, open: float = 0, high: float = 0, low: float = 0, close: float = 0, volume: float = 0) -> None:
        self.open = open
        self.high = high
        self.low = low
        self.close = close
        self.volume = volume

        return

