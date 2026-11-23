from .bipop import BIPOPCMAES
from .jso import JSO
from .lshade import LSHADE
from .pycma_bipop import LQCMA, BIPOPaCMA

ALGORITHMS = {
    LSHADE.name: LSHADE,
    BIPOPCMAES.name: BIPOPCMAES,
    BIPOPaCMA.name: BIPOPaCMA,
    LQCMA.name: LQCMA,
    JSO.name: JSO,
}


def get_algorithm(name):
    return ALGORITHMS[name]
