from dataclasses import dataclass


@dataclass
class Stazione:
    id: int
    nome: str
    localita: str
    attiva: bool

    def __str__(self):
        return f" {self.nome} "

    def __hash__(self) -> int:
        return hash(self.id)