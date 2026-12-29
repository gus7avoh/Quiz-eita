from pydantic import BaseModel, Field

# Cada acerto vale um ponto e o frontend cria quizzes com 5 perguntas.
# Se a quantidade mudar em SelectGame.vue, atualize este limite.
MAX_PONTOS = 5


class RankingEntryRequest(BaseModel):
    """Payload enviado pelo frontend quando a partida termina."""

    nome: str = Field(min_length=1)
    pontos: int = Field(ge=0, le=MAX_PONTOS)
    dificuldade: str = Field(min_length=1)


class RankingEntry(BaseModel):
    nome: str
    pontos: int
    dificuldade: str


class RankingResponse(BaseModel):
    ranking: list[RankingEntry]


class RankingCreatedResponse(BaseModel):
    added: bool


class RankingDeleteResponse(BaseModel):
    deleted: bool
