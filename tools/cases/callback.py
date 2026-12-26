import numpy as np
from sklearn import linear_model, callback
from sklearn.callback import _callback_context as callback_context

from cases import case

class Counter(callback.FitCallback):
    def __init__(self):
        self.ends = 0

    def setup(self, estimator, context):
        pass

    def teardown(self, estimator, context):
        pass

    def on_fit_task_begin(self, estimator, context):
        pass

    def on_fit_task_end(self, estimator, context):
        self.ends += 1

def context(callback):
    est = linear_model.LogisticRegression().set_callbacks(callback)
    return est, callback_context.CallbackContext._from_estimator(est, "fit", 0, 100, True)


def tasks():
    _, root = context(Counter())
    last = 0
    for _ in range(100):
        outer = root.subcontext("outer", max_subtasks=100)
        for _ in range(100):
            last += outer.subcontext("inner").task_id
    return np.array([last])

@case("100 tasks with 100 tasks inside each", features=['callback.CallbackContext'], tolerance=1e-12)
def CallbackContext():
    steps = 100
    return lambda: tasks()

def walk(callback):
    est, root = context(callback)
    for _ in range(100):
        outer = root.subcontext("outer", max_subtasks=100).call_on_fit_task_begin(estimator=est)
        for _ in range(100):
            outer.subcontext("inner").call_on_fit_task_begin(estimator=est).call_on_fit_task_end(estimator=est)
        outer.call_on_fit_task_end(estimator=est)
    return callback

@case("100 tasks with 100 tasks inside each", features=['callback.FitCallback'], tolerance=1e-12)
def FitCallback():
    steps = 100
    return lambda: walk(Counter()).ends

class Nested(callback.AutoPropagatedCallbackMixin, Counter):
    def __init__(self):
        super().__init__()
        self.max_propagation_depth = 1

@case("100 tasks with 100 tasks inside each", features=['callback.AutoPropagatedCallbackMixin'], tolerance=1e-12)
def AutoPropagatedCallbackMixin():
    steps = 100
    return lambda: walk(Nested()).ends
