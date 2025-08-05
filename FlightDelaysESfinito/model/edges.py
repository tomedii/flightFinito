from dataclasses import dataclass
from model.nodes import Airport


@dataclass
class Arco:
    aeroportoP: Airport
    aeroportoA: Airport
    peso: int
