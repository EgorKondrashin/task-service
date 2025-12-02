from pydantic import UUID4, BaseModel  # noqa: INP001


class UserStatsRequest(BaseModel):
    id: UUID4
    full_name: str
    email: str


class UserStats(UserStatsRequest):
    tasks_executor_count: int
    tasks_watching_count: int


class UserStatsResponse(BaseModel):
    payload: UserStats
