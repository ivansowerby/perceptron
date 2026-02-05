from math import ceil

def split_train_test(X, y,
        ratio: float = 0.7
    ) -> tuple[list, list, list, list]:
    n_samples = len(y)
    if n_samples != len(X):
        raise IndexError(
            'inputs and labels are not of the same length'
        )
    train_size = ceil(n_samples * ratio)
    test_size = n_samples - train_size
    return (
        X[:train_size],
        y[:train_size],
        X[-test_size:],
        y[-test_size:]
    )
