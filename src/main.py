from __future__ import annotations
from typing import Callable, Optional, Generator
import data
import data.operations as op
import initialisers as initialiser
from data.utils import map_deep
from utils import mul
import evaluation as eval
# import visualisation as visualise
import matplotlib
import matplotlib.pyplot as plt

# matplotlib.use('Agg')

class Perceptron:
    BIAS = 1

    def __init__(self,
            n_features: int, 
            alpha: float = 0.1,
            activation_func: Callable[[float], bool|int] = float(0).__lt__,
            weights_init: Callable[[int], list[float]] = initialiser.random_weights
        ) -> None:
        self._n = n_features
        self.alpha = alpha
        self.activation_func = activation_func 
        self._init = weights_init
        self._weights = weights_init(n_features + 1)
        self._plot = None

    def train(self,
            X: list[list[float]],
            y: list[float],
            visualise: bool = False,
            *,
            callback: Optional[Callable[[Perceptron], None]] = None
        ) -> Perceptron:
        y_pred_gen = self._test(X)
        for X_i, truth, pred in zip(X, y, y_pred_gen):
            inputs = [1, *X_i]
            error = truth - pred
            for i in range(len(inputs)):
                delta_i = self.alpha * error * inputs[i] 
                self._weights[i] += delta_i
            if visualise: self.__visualise__()
            if callback != None: callback(self)
        return self
    
    def _test(self,
            X: list[float]
        ) -> Generator[bool, None, None]:
        y = []
        for X_i in X:
            inputs = [Perceptron.BIAS, *X_i]
            z = sum(
                (mul(comb)
                 for comb in zip(inputs, self._weights))
            )
            y_i = self.activation_func(z)
            yield int(y_i) if type(y_i) == bool else y_i
    
    def test(self, X: list[float]) -> list[bool]:
        return list(self._test(X))
    
    @staticmethod
    def _plot_2d(
            fig, ax,
            perceptron: Perceptron
        ) -> None:
        x_0, x_1 = ax.get_xlim()
        w_0, w_1, w_2 = perceptron._weights
        f = lambda x: -(w_0 * perceptron.BIAS + w_1 * x) / w_2
        y_0, y_1 = f(x_0), f(x_1)
        ax.plot([x_0, x_1], [y_0, y_1])

    def __visualise__(self,
            delay: float = 0
        ) -> None:
        def axsetup(ax) -> None:
            ax.set_xlim(-2, 2)
            ax.set_ylim(-2, 2)
            ax.axhline(0, color = 'black')
            ax.axvline(0, color = 'black')
            ax.grid(True, which = 'both')
            ax.set_xlabel('x_1')
            ax.set_ylabel('x_2')
            ax.set_title('2D Perceptron Demo')

        if self._n == 2:
            if self._plot == None:
                fig, ax = plt.subplots()
                self._plot = (fig, ax)
                plt.show()
            else:
                try:
                    fig, ax = self._plot
                except:
                    return None
            ax.clear()
            axsetup(ax)
            Perceptron._plot_2d(fig, ax, self)
            fig.canvas.draw()
            fig.canvas.flush_events()
    
    def __repr__(self) -> None:
        stringified_weights = list(map(str, self._weights))
        return (f'Perceptron(dim={self._n},alpha={self.alpha}) ' +
                'with weights:\n' +
                '\t' + ','.join(
                    (f'w_{i}'
                     for i in range(self._n+1))
                ) + '\n' +
                '\t' + ','.join(stringified_weights))

if __name__ == '__main__':
    plt.ion()
    from sys import argv
    import os

    args = argv[1:]
    sample_size = 100 if len(args) == 0 else int(args[0])
    
    samples = tuple(map_deep(int, op.sample_and(sample_size)))
    X_train, y_train, X_test, y_test = data.split_train_test(
        *samples, 0.7
    )
    perceptron = Perceptron(
        n_features = 2
    )

    def training_step_callback(perceptron: Perceptron) -> None:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(perceptron)
        print(end = '\n')
        plt.pause(0.1)

    perceptron.train(
        X_train, y_train,
        visualise = True,
        callback = training_step_callback
    )
    
    y_pred = perceptron.test(X_test)
    print(y_test, y_pred, sep = '\n')
    accuracy = eval.accuracy(
        truths = y_test,
        preds = y_pred
    )
    print(f'Accuracy: {accuracy}')
