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

class Screen:
    # Stands in for rich, which only draws.
    def add_task(self, description, total):
        return 0

from sklearn.callback import _progressbar

def progress():
    screen = Screen()
    info = lambda name, i, n: dict(task_name=name, task_id=i, max_subtasks=n, estimator_name="Model", source_estimator_name=None, source_task_name=None)
    root = _progressbar.RichTask(screen, info("fit", 0, 100), depth=0)
    for i in range(100):
        root.get_descendants([0, i])[-2].children[i] = _progressbar.RichTask(screen, info("outer", i, 100), depth=1)
        for j in range(100):
            # As in scikit-learn, tasks that hold no others are only noted when they end.
            *around, _ = root.get_descendants([0, i, j])
            around[-1].children[j] = _progressbar.RichTask(screen, {}, depth=2)
        done = root.get_descendants([0, i])[-1]
        done.completed = done.total
    return np.array([root.progress])

@case("100 tasks with 100 tasks inside each; no drawing on either side", features=['callback.ProgressBar'], tolerance=1e-12)
def ProgressBar():
    steps = 100
    return lambda: progress()

def score_log():
    log = callback.ScoringMonitorLog(None, "Model", None, [{"task_id_path": (0, i), "score": float(i)} for i in range(10_000)], [])
    return np.array([row["score"] for row in log.train_scores])

@case("A log of 10000 scores", features=['callback.ScoringMonitorLog'], tolerance=1e-12)
def ScoringMonitorLog():
    steps = 100
    return lambda: score_log()

def monitored():
    monitor = callback.ScoringMonitor(scoring_train=lambda model, x, y: float(model))
    est, root = context(monitor)
    root.max_subtasks = None
    monitor.setup(est, root)
    for i in range(10_000):
        monitor.on_fit_task_end(est, root.subcontext("round"), X=0, y=0, fitted_estimator=i + 1)
    return np.array([row["score"] - 1 for row in monitor.get_logs().train_scores])

@case("10000 scores in one fit; the scores themselves cost nothing", features=['callback.ScoringMonitor'], tolerance=1e-12)
def ScoringMonitor():
    steps = 100
    return lambda: monitored()

class Idle(callback.CallbackSupportMixin):
    @callback.with_callbacks
    def fit(self, i):
        context = self._init_callback_context().call_on_fit_task_begin(estimator=self)
        context.call_on_fit_task_end(estimator=self, X=i, y=0, reconstruction_attributes=dict)
        return self

def managed():
    monitor = callback.ScoringMonitor(scoring_train=lambda model, x, y: float(x))
    model = Idle().set_callbacks(monitor)
    for i in range(1_000):
        model.fit(i)
    return np.array([log.train_scores[0]["score"] for log in monitor.get_logs("all")])

@case("1000 fits that only record a score", features=['callback.with_callbacks'], tolerance=1e-12)
def with_callbacks():
    steps = 100
    return lambda: managed()
