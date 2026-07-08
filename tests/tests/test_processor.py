from compression_strategy import CompressionStrategy

def test_compression():

    strategy = CompressionStrategy(0.85)

    result = strategy.process([100])

    assert result[0] == 85
