from dataclasses import dataclass


@dataclass
class Tratta():
    id: int
    id_stazione1: int
    id_stazione2: int
    anno: int

    def __str__(self):
        return f"{self.id} {self.id_stazione1} {self.id_stazione2} {self.anno}"

    def __eq__(self, other):
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)